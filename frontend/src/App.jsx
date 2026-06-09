import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [error, setError] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!error.trim()) return;

    setLoading(true);

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/debug",
        {
          error: error,
        }
      );

      setAnswer(response.data.answer);
    } catch (err) {
      setAnswer(
        "Failed to connect to backend."
      );
    }

    setLoading(false);
  };

  const clearAll = () => {
    setError("");
    setAnswer("");
  };

  const copyAnswer = () => {
    navigator.clipboard.writeText(answer);
  };

  return (
    <div className="app">

      <div className="navbar">
        <h1>AI Debugging Assistant</h1>

        <p>
          AI-Powered Root Cause Analysis using
          RAG, ChromaDB, Cross-Encoder Reranking
          and Gemini
        </p>
      </div>

      <div className="main-layout">

        <div className="content">

          <div className="input-card">

            <h2>Paste Your Error</h2>

            <textarea
              placeholder="Paste stack trace or error message..."
              value={error}
              onChange={(e) =>
                setError(e.target.value)
              }
            />

            <div className="button-group">

              <button
                className="analyze-btn"
                onClick={handleSubmit}
              >
                Analyze Error
              </button>

              <button
                className="clear-btn"
                onClick={clearAll}
              >
                Clear
              </button>

            </div>

            {loading && (
              <div className="loader">
                Searching Knowledge Base...
              </div>
            )}

          </div>

          {answer && (
            <div className="response-card">

              <div className="response-header">

                <h2>
                  Analysis Result
                </h2>

                <button
                  className="copy-btn"
                  onClick={copyAnswer}
                >
                  Copy
                </button>

              </div>

              <pre>
                {answer}
              </pre>

            </div>
          )}

        </div>

      </div>

    </div>
  );
}

export default App;