"use client";
import { useState } from "react";

export default function Home() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);

  async function uploadFile() {
    if (!file) return;

    setUploading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      await fetch("http://127.0.0.1:8000/api/upload", {
        method: "POST",
        body: formData,
      });
      alert("File upload successfully!");
    } catch (err) {
      alert("Upload failed.");
    }

    setUploading(false);
  }

  async function askQuestion() {
    if (!question) return;

    setLoading(true);
    setAnswer("");
    setSources([]);

    try {
      const res = await fetch("http://127.0.0.1:8000/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });

      const data = await res.json();
      setAnswer(data.answer);
      setSources(data.sources || []);
    } catch (err) {
      setAnswer("Something went wrong.");
    }

    setLoading(false);
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 flex items-center justify-center px-4">
      <div className="bg-white w-full max-w-3xl rounded-2xl shadow-2xl p-8">
        {/* Header */}
        <div className="mb-6">
          <h1 className="text-3xl font-semibold text-gray-800">
            RAG AI Assistant
          </h1>
          <p className="text-gray-500 mt-1">
            Ask questions from your documents with source citations
          </p>
        </div>
        {/* Uploading File */}
        <div className="b-6 border border-dashed border-gray-300 p-4 rounded-lg bg-gray-50">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Upload Document
          </label>
          <input
            type="file"
            accept=".pdf"
            onChange={(e) => setFile(e.target.files[0])}
            className="block w-full text-sm text-gray-500 file:mr-4 file:py=2 px-4
          file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
          />
          <button
            onClick={uploadFile}
            disabled={uploading}
            className={`mt-3 w-full py-2 rounded-lg text-white ${uploading ? "bg-blue-400 cursor-not-allowed" : "bg-blue-600 hover:bg-blue-700"}`}
          >
            {uploading ? "Uploading..." : "Uplaod & Index"}
          </button>
        </div>

        {/* Input */}
        <textarea
          rows={4}
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask something..."
          className="w-full border border-gray-300 rounded-lg p-3 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
        />

        {/* Button */}
        <button
          onClick={askQuestion}
          disabled={loading}
          className={`w-full mt-4 py-3 rounded-lg font-medium text-white transition 
          ${
            loading
              ? "bg-blue-400 cursor-not-allowed"
              : "bg-blue-600 hover:bg-blue-700"
          }`}
        >
          {loading ? "Thinking..." : "Ask Question"}
        </button>

        {/* Response */}
        {answer && (
          <div className="mt-8 bg-slate-50 border border-slate-200 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-gray-800 mb-2">Answer</h3>
            <p className="text-gray-700 leading-relaxed whitespace-pre-line">
              {answer}
            </p>

            {sources.length > 0 && (
              <div className="mt-6">
                <h4 className="text-md font-semibold text-gray-800 mb-2">
                  Sources
                </h4>
                <ul className="space-y-2 text-sm text-gray-600">
                  {sources.map((src) => (
                    <li
                      key={src.id}
                      className="bg-white border border-gray-200 rounded-md px-3 py-2 shadow-sm"
                    >
                      <span className="font-medium text-blue-600">
                        [{src.id}]
                      </span>{" "}
                      {src.source}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}
      </div>
    </main>
  );
}
