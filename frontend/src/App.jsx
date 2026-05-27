import { useState } from "react";
import SearchPage from "./pages/SearchPage";
import Dashboard from "./pages/Dashboard";
import "./index.css";

function App() {
  
  const [currentPage, setCurrentPage] = useState("search");
//python -m uvicorn app.main:app --reload
  return (
    <div className="app">
      {/* Навігація */}
      <nav className="navbar">
        <h1> Веб Краулер</h1>
        <div className="nav-links">
          <button
            className={currentPage === "search" ? "active" : ""}
            onClick={() => setCurrentPage("search")}
          >
            Пошук
          </button>
          <button
            className={currentPage === "dashboard" ? "active" : ""}
            onClick={() => setCurrentPage("dashboard")}
          >
            Панель керування
          </button>
        </div>
      </nav>

      {/* Контент */}
      <main className="main-content">
        {currentPage === "search" ? <SearchPage /> : <Dashboard />}
      </main>
    </div>
  );
}

export default App;
