const estiloLink = "underline underline-offset-2 hover:no-underline";

export function Rodape() {
  return (
    <footer className="border-t border-foreground/15 px-6 py-6 text-center text-sm">
      <p>
        Dados de{" "}
        <a className={estiloLink} href="https://github.com/JeffSackmann">
          Jeff Sackmann
        </a>{" "}
        /{" "}
        <a className={estiloLink} href="https://www.tennisabstract.com/">
          Tennis Abstract
        </a>
        , sob a licença{" "}
        <a
          className={estiloLink}
          href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br"
          rel="license"
        >
          CC BY-NC-SA 4.0
        </a>
        .
      </p>
      <p className="mt-1">
        As estatísticas deste site são calculadas a partir dos dados originais.
      </p>
    </footer>
  );
}
