# web

Site estático do tennis-analytics, em Next.js (App Router), TypeScript e Tailwind.

```bash
npm install          # instala as dependências
npm run dev          # desenvolvimento em http://localhost:3000
npm run build        # gera o site estático em out/
npm run lint         # ESLint + Prettier
npm run typecheck    # checagem de tipos
npm test             # testes (Vitest + Testing Library)
npm run format       # formata os arquivos com o Prettier
```

- `app/`: páginas e layout
- `components/`: componentes React
- `__tests__/`: testes

Como o site é exportado (`output: "export"`), recursos que dependem de servidor
(cookies, Server Actions, ISR, otimização padrão de imagens) não estão disponíveis.
