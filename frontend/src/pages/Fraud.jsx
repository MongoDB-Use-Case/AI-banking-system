import { useState } from "react";
import api from "../services/api";

const Fraud = () => {
  const [customerId, setCustomerId] = useState("");
  const [fraudData, setFraudData] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchFraud = async () => {
    if (!customerId) {
      alert("Please enter a Customer ID");
      return;
    }

    try {
      setLoading(true);

      const response = await api.get(`/fraud/${customerId}`);

      console.log(response.data);

      setFraudData(response.data);

    } catch (error) {
      console.error(error);
      alert("Unable to fetch fraud insights.");
      setFraudData(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>Fraud Insights</h2>

      <br />

      <input
        type="number"
        placeholder="Enter Customer ID"
        value={customerId}
        onChange={(e) => setCustomerId(e.target.value)}
        style={{
          padding: "8px",
          width: "220px",
        }}
      />

      <button
        onClick={fetchFraud}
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

      {fraudData && (
        <div
          style={{
            background: "#fff",
            padding: "20px",
            borderRadius: "10px",
            boxShadow: "0 2px 10px rgba(0,0,0,0.1)",
            maxWidth: "750px",
          }}
        >
          <h3>Risk Assessment</h3>

          <p>
            <strong>Risk Score:</strong>{" "}
            {fraudData.risk_assessment.risk_score}
          </p>

          <p>
            <strong>Risk Level:</strong>{" "}
            {fraudData.risk_assessment.risk_level}
          </p>

          <p>
            <strong>Overall Status:</strong>{" "}
            {fraudData.risk_assessment.overall_status}
          </p>

          <hr />

          <h3>Fraud Summary</h3>

          <p>{fraudData.fraud_summary}</p>

          <hr />

          <h3>Positive Indicators</h3>

          <ul>
            {fraudData.positive_indicators.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>

          <hr />

          <h3>Fraud Indicators</h3>

          {fraudData.fraud_indicators.length === 0 ? (
            <p>No fraud indicators detected.</p>
          ) : (
            <ul>
              {fraudData.fraud_indicators.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          )}

          <hr />

          <h3>Alerts</h3>

          {fraudData.alerts.length === 0 ? (
            <p>No alerts.</p>
          ) : (
            <ul>
              {fraudData.alerts.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          )}

          <hr />

          <h3>Recommended Actions</h3>

          <ul>
            {fraudData.recommended_actions.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default Fraud;