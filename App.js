import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [messages, setMessages] = useState([]);
  const [query, setQuery] = useState("");

  const uploadFile = async () => {
    const formData = new FormData();
    formData.append("file", file);

    await axios.post("http://localhost:5000/upload", formData);
    alert("File uploaded!");
  };

  const sendMessage = async () => {
    if (!query) return;

    const userMessage = { sender: "user", text: query };
    setMessages((prev) => [...prev, userMessage]);

    const res = await axios.post("http://localhost:5000/ask", {
      query: query,
    });

    const botMessage = { sender: "bot", text: res.data.answer };
    setMessages((prev) => [...prev, botMessage]);

    setQuery("");
  };

  return (
    <div style={{ textAlign: "center" }}>
      <h1>💬 RAG Chat Assistant</h1>

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={uploadFile}>Upload</button>

      <div style={{ height: "400px", overflowY: "auto", border: "1px solid gray", margin: "20px" }}>
        {messages.map((msg, i) => (
          <div
            key={i}
            style={{
              textAlign: msg.sender === "user" ? "right" : "left",
              margin: "10px",
            }}
          >
            <span
              style={{
                padding: "10px",
                borderRadius: "10px",
                background: msg.sender === "user" ? "#007bff" : "#ddd",
                color: msg.sender === "user" ? "white" : "black",
              }}
            >
              {msg.text}
            </span>
          </div>
        ))}
      </div>

      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask something..."
      />
      <button onClick={sendMessage}>Send</button>
    </div>
  );
}

function App() {
  return <h1 style={{color:"red"}}>THIS IS WORKING</h1>;
}

export default App;