import { useState, useEffect } from "react";
import axios from "axios";

function Dashboard() {
  const [url, setUrl] = useState("");
  const [depth, setDepth] = useState(1);
  const [status, setStatus] = useState(null);
  const [pages, setPages] = useState([]);
  const [message, setMessage] = useState("");

  // Автоматично оновлюємо статус кожні 2 секунди
  useEffect(() => {
    const interval = setInterval(async () => {
      try {
        const response = await axios.get(
          "http://127.0.0.1:8000/crawler/status",
        );
        setStatus(response.data);
      } catch (error) {
        console.error("Помилка статусу:", error);
      }
    }, 2000);

    return () => clearInterval(interval);
  }, []);

  // Завантажуємо всі сторінки
  useEffect(() => {
    loadPages();
  }, []);

  const loadPages = async () => {
    try {
      const response = await axios.get("http://127.0.0.1:8000/search/pages");
      setPages(response.data);
    } catch (error) {
      console.error("Помилка завантаження сторінок:", error);
    }
  };

  const startCrawler = async () => {
    if (!url.trim()) return;
    try {
      const response = await axios.post("http://127.0.0.1:8000/crawler/start", {
        url,
        depth: parseInt(depth),
      });
      setMessage(response.data.message);
    } catch (error) {
      setMessage("Помилка запуску краулера");
    }
  };
  const stopCrawler = async () => {
    try {
      const response = await axios.post("http://127.0.0.1:8000/crawler/stop");
      setMessage(response.data.message);
    } catch (error) {
      setMessage("Помилка зупинки краулера");
    }
  };

  const deletePages = async () => {
    try {
      await axios.delete("http://127.0.0.1:8000/search/pages");
      setMessage("Всі сторінки видалено");
      setPages([]);
    } catch (error) {
      setMessage("Помилка видалення");
    }
  };

  return (
    <div className="dashboard">
      <h2> Панель керування краулером</h2>

      {/* Форма запуску */}
      <div className="crawler-form">
        <h3> Запустити краулер</h3>
        <input
          type="text"
          placeholder="Введіть URL (наприклад http://books.toscrape.com)"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />
        <div className="depth-selector">
          <label>Глибина обходу:</label>
          <select value={depth} onChange={(e) => setDepth(e.target.value)}>
            <option value={1}>1 — Тільки головна сторінка</option>
            <option value={2}>2 — Головна + посилання</option>
            <option value={3}>3 — Глибокий обхід</option>
          </select>
        </div>
        <button onClick={startCrawler} className="btn-start">
          Запустити
        </button>
        <button onClick={stopCrawler} className="btn-stop">
          Зупинити
        </button>
      </div>

      {/* Повідомлення */}
      {message && <p className="message">{message}</p>}

      {/* Статус краулера */}
      {status && (
        <div className="status-box">
          <h3> Статус краулера</h3>
          <p>
            Стан:{" "}
            <span className={status.is_running ? "running" : "stopped"}>
              {status.is_running ? " Працює" : " Зупинено"}
            </span>
          </p>
          <p>Поточний URL: {status.current_url || "—"}</p>
          {status.error && <p className="error">Помилка: {status.error}</p>}
        </div>
      )}

      {/* Статистика */}
      <div className="stats-box">
        <h3>Статистика</h3>
        <p>
          Проіндексовано сторінок: <strong>{pages.length}</strong>
        </p>
        <button onClick={loadPages} className="btn-refresh">
           Оновити
        </button>
        <button onClick={deletePages} className="btn-delete">
           Видалити всі
        </button>
      </div>

      {/* Список сторінок */}
      <div className="pages-list">
        <h3> Проіндексовані сторінки</h3>
        {pages.length === 0 ? (
          <p>Поки немає проіндексованих сторінок</p>
        ) : (
          pages.map((page) => (
            <div key={page.id} className="page-item">
              <a href={page.url} target="_blank" rel="noreferrer">
                {page.title}
              </a>
              <span className="page-url">{page.url}</span>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default Dashboard;
