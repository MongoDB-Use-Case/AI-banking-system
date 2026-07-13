import { useState } from "react";
import api from "../services/api";

const Chat = () => {
  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  const askAI = async () => {
    if (!question.trim()) {
      alert("Please enter a question.");
      return;
    }

    try {
      setLoading(true);

      const res = await api.post("/chat/", {
        question: question,
      });

      console.log("CHAT RESPONSE:", res.data);

      setResponse(res.data);

    } catch (error) {
      console.error(error);

      if (error.response) {
        alert(JSON.stringify(error.response.data));
      } else {
        alert("Unable to contact AI Banking Assistant.");
      }

      setResponse(null);

    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>AI Banking Assistant</h2>

      <br />

      <textarea
        rows={5}
        style={{
          width: "100%",
          maxWidth: "800px",
          padding: "10px",
          fontSize: "16px",
        }}
        placeholder={`Examples:
Summarize customer 519
Who is customer 519?
Recommend products for customer 519
Is customer 519 risky?
Give complete profile of customer 519`}
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <br />
      <br />

      <button
        onClick={askAI}
        style={{
          padding: "10px 20px",
          cursor: "pointer",
        }}
      >
        Ask AI
      </button>

      <br />
      <br />

      {loading && <h3>Thinking...</h3>}

      {response && (
        <div
          style={{
            background: "#fff",
            padding: "20px",
            borderRadius: "10px",
            boxShadow: "0 2px 10px rgba(0,0,0,0.15)",
            maxWidth: "900px",
          }}
        >
          <h2>AI Response</h2>

          <hr />

          <p>
            <strong>Success:</strong>{" "}
            {response.success ? "Yes" : "No"}
          </p>

          <p>
            <strong>Intent:</strong>{" "}
            {response.intent}
          </p>

          <p>
            <strong>Customer ID:</strong>{" "}
            {response.customer_id}
          </p>

          <hr />

          <h3>Answer</h3>

          <div
            style={{
              whiteSpace: "pre-wrap",
              lineHeight: "1.7",
            }}
          >
            {response.answer}
          </div>
        </div>
      )}
    </div>
  );
};

export default Chat;