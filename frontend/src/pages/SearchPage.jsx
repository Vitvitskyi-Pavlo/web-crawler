import { useState } from "react";
import axios from "axios";

function SearchPage() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  const handleSearch = async () => {
    if (!query.trim()) return;
    setLoading(true);
    setSearched(true);
    try {
      const response = await axios.get("http://127.0.0.1:8000/search/", {
        params: { query },
      });
      setResults(response.data);
    } catch (error) {
      console.error("Помилка пошуку:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter") handleSearch();
  };

  const highlightText = (text, query) => {
    if (!query.trim() || !text) return text;
    const parts = text.split(new RegExp(`(${query})`, "gi"));
    return parts.map((part, index) =>
      part.toLowerCase() === query.toLowerCase() ? (
        <mark key={index} className="highlight">
          {part}
        </mark>
      ) : (
        part
      ),
    );
  };

  const getLink = (url) => {
    return url + "#:~:text=" + encodeURIComponent(query);
  };

  return (
    <div className="search-page">
      <h2> Пошук по проіндексованих сторінках</h2>

      <div className="search-bar">
        <input
          type="text"
          placeholder="Введіть слово для пошуку..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyPress={handleKeyPress}
        />
        <button onClick={handleSearch}>Шукати</button>
      </div>

      {loading && <p className="loading"> Шукаємо...</p>}

      {!loading && searched && (
        <div className="results">
          <p className="results-count">Знайдено: {results.length} сторінок</p>
          {results.length === 0 ? (
            <p className="no-results">Нічого не знайдено</p>
          ) : (
            results.map((page) => (
              <div key={page.id} className="result-card">
                <h3>
                  <a href={getLink(page.url)} target="_blank" rel="noreferrer">
                    {highlightText(page.title, query)}
                  </a>
                </h3>
                <p className="result-url">{page.url}</p>
                <p className="result-content">
                  {highlightText(page.content, query)}
                </p>
              </div>
            ))
          )}
        </div>
      )}
    </div>
  );
}

export default SearchPage;
