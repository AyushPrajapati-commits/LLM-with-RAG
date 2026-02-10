"use client";
import { useState } from "react";

export default function Home() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [activeSource, setActiveSource] = useState(null);
  const [loading, setLoading] = useState(false);

  async function askQuestion() {
    if (!question) return;
    setLoading(true);
    setAnswer("");

    const res = await fetch("http://127.0.0.1:8000/api/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ question }),
    });

    const data = await res.json();
    setAnswer(data.answer);
    setSources(data.sources || []);
    setActiveSource(null)
    setLoading(false);
  }
  
  function renderAnswerWithCitations(text) {
    const parts = text.split(/(\[Source:.*?\])/g);

    return parts.map((part, index) => {
      if (part.startsWith("[Source:")) {
        const source = part.replace("[Source:", "").replace("[", "").trim();
        return(
          <button key={index} onClick={() => setActiveSource(source)} style={{
            marginLeft: 4,
            color: "blue",
            textDecoration: "underline",
            background: "none",
            border: "none",
            cursor: "pointer",
          }}>
            [{source}]
          </button>
        );
      }
      return <span key={index}>{part}</span>;
    });
  }

  return (
    <main
      style={{ maxWidth: 800, margin: "40px auto", fontFamily: "sans-serif" }}
    >
      <h1>RAG Chat</h1>
      <textarea
        rows={4}
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask Something..."
        style={{ width: "100%", padding: "8px 16px" }}
      />
        <button
          onClick={askQuestion}
          disabled={loading}
          style={{ marginTop: 10, padding: "8px 16px" }}
        >
          {loading ? "Thinking..." : "Ask"}
        </button>
        {answer && (
          <div style={{marginTop: 20}}>
            <h3>Answer</h3>
            <p>{renderAnswerWithCitations(answer)}</p>
          </div>
        )}
        {activeSource && (
          <div style={{
            marginTop: 20,
            padding: 16,
            border: "1px solid #ddd",
            borderRadius: 6,
            background: "#f9f9f9"
          }}>
            <h4>Source: {activeSource}</h4>
            {sources.filter((s) => s.source === activeSource)
            .map((s, idx) => (
              <p key={idx} style={{fontSize: 14}}>
                {s.content}
              </p>
            ))}
          </div>
        )}
    </main>
  );
}
