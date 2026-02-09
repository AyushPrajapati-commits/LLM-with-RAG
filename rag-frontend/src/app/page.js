"use client";
import { useState } from "react";

export default function Home() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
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
    setLoading(false);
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
            <p>{answer}</p>
          </div>
        )}
    </main>
  );
}
