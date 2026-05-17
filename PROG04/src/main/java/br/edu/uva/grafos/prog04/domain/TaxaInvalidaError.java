package br.edu.uva.grafos.prog04.domain;

public final class TaxaInvalidaError extends ErroDeDominio {
    public TaxaInvalidaError(double taxa) {
        super(String.format("Taxa de desconto %.2f%% inválida. Informe um valor entre 0 e 100.", taxa));
    }
}
