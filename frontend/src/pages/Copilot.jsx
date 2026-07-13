import { useState } from "react";
import api from "../services/api";

const Copilot = () => {
  const [customerId, setCustomerId] = useState("");
  const [copilotData, setCopilotData] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchCopilot = async () => {
    if (!customerId) {
      alert("Please enter a Customer ID");
      return;
    }

    try {
      setLoading(true);

      const response = await api.get(`/copilot/customer/${customerId}`);

      console.log(response.data);

      setCopilotData(response.data);

    } catch (error) {
      console.error(error);
      alert("Unable to fetch RM Copilot data.");
      setCopilotData(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>RM Copilot</h2>

      <br />

      <input
        type="number"
        placeholder="Enter Customer ID"
        value={customerId}
        onChange={(e) => setCustomerId(e.target.value)}
        style={{ padding: "8px", width: "220px" }}
      />

      <button
        onClick={fetchCopilot}
        style={{
          marginLeft: "10px",
          padding: "8px 15px",
        }}
      >
        Search
      </button>

      <br />
      <br />

      {loading && <h3>Loading...</h3>}

      {copilotData && (
        <div
          style={{
            background: "#fff",
            padding: "20px",
            borderRadius: "10px",
            boxShadow: "0 2px 10px rgba(0,0,0,0.1)",
          }}
        >
          <h3>Customer Profile</h3>

          <p>
            <strong>Segment:</strong>{" "}
            {copilotData.copilot.customer_profile.segment}
          </p>

          <p>
            <strong>Income Level:</strong>{" "}
            {copilotData.copilot.customer_profile.income_level}
          </p>

          <p>
            <strong>Credit Health:</strong>{" "}
            {copilotData.copilot.customer_profile.credit_health}
          </p>

          <hr />

          <h3>Financial Health</h3>

          <p>
            {copilotData.copilot.financial_health.summary}
          </p>

          <p>
            <strong>Risk Level:</strong>{" "}
            {copilotData.copilot.financial_health.risk_level}
          </p>

          <hr />

          <h3>Recommended Products</h3>

          <ul>
            {copilotData.copilot.recommended_products.map((product, index) => (
              <li key={index}>{product}</li>
            ))}
          </ul>

          <hr />

          <h3>RM Actions</h3>

          <ul>
            {copilotData.copilot.rm_actions.map((action, index) => (
              <li key={index}>{action}</li>
            ))}
          </ul>

          <hr />

          <h3>Executive Summary</h3>

          <p>{copilotData.copilot.executive_summary}</p>
        </div>
      )}
    </div>
  );
};

export default Copilot;