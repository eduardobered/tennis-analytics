import type { Metadata } from "next";
import { Geist } from "next/font/google";
import { Rodape } from "@/components/rodape";
import "./globals.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "tennis-analytics",
  description: "Análises estatísticas de tênis ATP e WTA.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="pt-BR" className={`${geistSans.variable} h-full antialiased`}>
      <body className="flex min-h-full flex-col">
        <div className="flex flex-1 flex-col">{children}</div>
        <Rodape />
      </body>
    </html>
  );
}
