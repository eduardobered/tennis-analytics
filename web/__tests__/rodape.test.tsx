import { render, screen } from "@testing-library/react";
import { expect, test } from "vitest";
import { Rodape } from "@/components/rodape";

test("o rodapé credita a fonte dos dados e aponta para a licença", () => {
  render(<Rodape />);

  expect(screen.getByRole("contentinfo")).toHaveTextContent(
    "Dados de Jeff Sackmann / Tennis Abstract, sob a licença CC BY-NC-SA 4.0.",
  );
  expect(screen.getByRole("link", { name: "CC BY-NC-SA 4.0" })).toHaveAttribute(
    "href",
    "https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br",
  );
});
