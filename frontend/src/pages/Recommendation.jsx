import { useState } from "react";
import api from "../services/api";

const Recommendation = () => {
  const [customerId, setCustomerId] = useState("");
  const [recommendation, setRecommendation] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchRecommendation = async () => {
    if (!customerId) {
      alert("Please enter a Customer ID");
      return;
    }

    try {
      setLoading(true);

      const response = await api.get(`/recommendation/${customerId}`);

      console.log(response.data);

      setRecommendation(response.data);

    } catch (error) {
      console.error(error);
      alert("Unable to fetch recommendations.");
      setRecommendation(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>Product Recommendation</h2>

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
        onClick={fetchRecommendation}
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

      {recommendation && (
        <div
          style={{
            background: "#fff",
            padding: "20px",
            borderRadius: "10px",
            boxShadow: "0 2px 10px rgba(0,0,0,0.1)",
            maxWidth: "700px",
          }}
        >
          <h3>Primary Recommendation</h3>

          <p>
            <strong>Product:</strong>{" "}
            {recommendation.primary_recommendation.name}
          </p>

          <p>
            <strong>Score:</strong>{" "}
            {recommendation.primary_recommendation.score}
          </p>

          <p>
            <strong>Reason:</strong>{" "}
            {recommendation.primary_recommendation.reason}
          </p>

          <hr />

          <h3>Other Recommendations</h3>

          <ul>
            {recommendation.other_recommendations.map((item, index) => (
              <li key={index}>
                <strong>{item.name}</strong>
                <br />
                Score: {item.score}
                <br />
                Reason: {item.reason}
                <br />
                <br />
              </li>
            ))}
          </ul>

          <hr />

          <h3>Analytics Used</h3>

          <p>
            <strong>Total Transactions:</strong>{" "}
            {recommendation.analytics_used.total_transactions}
          </p>

          <p>
            <strong>Total Spent:</strong>{" "}
            ${recommendation.analytics_used.total_spent}
          </p>

          <p>
            <strong>Cards Owned:</strong>{" "}
            {recommendation.analytics_used.cards_owned}
          </p>

          <p>
            <strong>Credit Score:</strong>{" "}
            {recommendation.analytics_used.credit_score}
          </p>

          <p>
            <strong>Debt to Income Ratio:</strong>{" "}
            {recommendation.analytics_used.debt_to_income_ratio}
          </p>
        </div>
      )}
    </div>
  );
};

export default Recommendation;