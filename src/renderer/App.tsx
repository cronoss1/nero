import { useState } from "react";
import Home from "./pages/Home";
import Tarefas from "./pages/Tarefas";
import Planejador from "./pages/Planejador";
import Distracoes from "./pages/Distracoes";
import Nero from "./pages/Nero";
import Configuracoes from "./pages/Configuracoes";

type Page = "home" | "tarefas" | "planejador" | "distracoes" | "nero" | "configuracoes";

const NAV: { id: Page; label: string }[] = [
  { id: "home", label: "Home" },
  { id: "tarefas", label: "Tarefas" },
  { id: "planejador", label: "Planejador" },
  { id: "distracoes", label: "Distrações" },
  { id: "nero", label: "NERO" },
  { id: "configuracoes", label: "Configurações" },
];

export default function App() {
  const [page, setPage] = useState<Page>("home");

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="logo">NERO</div>
        <nav>
          {NAV.map((item) => (
            <button
              key={item.id}
              className={page === item.id ? "nav-item active" : "nav-item"}
              onClick={() => setPage(item.id)}
            >
              {item.label}
            </button>
          ))}
        </nav>
      </aside>
      <main className="content">
        {page === "home" && <Home />}
        {page === "tarefas" && <Tarefas />}
        {page === "planejador" && <Planejador />}
        {page === "distracoes" && <Distracoes />}
        {page === "nero" && <Nero />}
        {page === "configuracoes" && <Configuracoes />}
      </main>
    </div>
  );
}
