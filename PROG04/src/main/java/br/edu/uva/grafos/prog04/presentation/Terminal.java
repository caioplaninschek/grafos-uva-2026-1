package br.edu.uva.grafos.prog04.presentation;

import java.io.PrintStream;
import java.lang.foreign.*;
import java.lang.invoke.MethodHandle;
import java.nio.charset.StandardCharsets;

final class Terminal {

    private Terminal() {}

    static void preparar() {
        habilitarUtf8Windows();
        try {
            System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));
            System.setErr(new PrintStream(System.err, true, StandardCharsets.UTF_8));
        } catch (Exception ignored) {}
    }

    // Chama SetConsoleCP/SetConsoleOutputCP/SetConsoleMode diretamente via FFM API
    // (equivalente ao ctypes do Python). Requer --enable-native-access=ALL-UNNAMED;
    // sem essa flag, lança IllegalCallerException que é silenciada pelo try-catch.
    private static void habilitarUtf8Windows() {
        if (!System.getProperty("os.name", "").toLowerCase().contains("win")) return;
        try (Arena arena = Arena.ofConfined()) {
            Linker       linker      = Linker.nativeLinker();
            SymbolLookup k32        = SymbolLookup.libraryLookup("kernel32", arena);
            FunctionDescriptor intFn = FunctionDescriptor.of(ValueLayout.JAVA_INT, ValueLayout.JAVA_INT);

            k32.find("SetConsoleCP").ifPresent(a -> {
                try { linker.downcallHandle(a, intFn).invoke(65001); } catch (Throwable t) {}
            });
            k32.find("SetConsoleOutputCP").ifPresent(a -> {
                try { linker.downcallHandle(a, intFn).invoke(65001); } catch (Throwable t) {}
            });

            k32.find("GetStdHandle").ifPresent(gshA -> {
                try {
                    MethodHandle gsh = linker.downcallHandle(gshA,
                            FunctionDescriptor.of(ValueLayout.ADDRESS, ValueLayout.JAVA_INT));
                    MemorySegment hOut = (MemorySegment) gsh.invoke(-11); // STD_OUTPUT_HANDLE

                    k32.find("GetConsoleMode").ifPresent(gcmA -> {
                        try {
                            MemorySegment modePtr = arena.allocate(ValueLayout.JAVA_INT);
                            int ok = (int) linker.downcallHandle(gcmA,
                                    FunctionDescriptor.of(ValueLayout.JAVA_INT,
                                            ValueLayout.ADDRESS, ValueLayout.ADDRESS))
                                    .invoke(hOut, modePtr);
                            if (ok != 0) {
                                k32.find("SetConsoleMode").ifPresent(scmA -> {
                                    try {
                                        linker.downcallHandle(scmA,
                                                FunctionDescriptor.of(ValueLayout.JAVA_INT,
                                                        ValueLayout.ADDRESS, ValueLayout.JAVA_INT))
                                                .invoke(hOut,
                                                        modePtr.get(ValueLayout.JAVA_INT, 0) | 0x0004);
                                    } catch (Throwable t) {}
                                });
                            }
                        } catch (Throwable t) {}
                    });
                } catch (Throwable t) {}
            });
        } catch (Exception ignored) {}
    }
}
