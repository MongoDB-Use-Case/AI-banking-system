import { useState } from "react";
import api from "../services/api";

import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
} from "recharts";

const COLORS = ["#0088FE", "#00C49F", "#FFBB28"];

const Analytics = () => {
  const [customerId, setCustomerId] = useState("");
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeCustomer = async () => {
    if (!customerId) {
      alert("Please enter Customer ID");
      return;
    }

    try {
      setLoading(true);

      const response = await api.get(`/copilot/customer/${customerId}`);

      setAnalytics(response.data);

    } catch (err) {
      console.error(err);
      alert("Customer not found.");
      setAnalytics(null);
    } finally {
      setLoading(false);
    }
  };

  const chipUsage =
    analytics &&
    Object.entries(analytics.analytics.chip_usage).map(([key, value]) => ({
      name: key,
      value,
    }));

  const topStates =
    analytics &&
    analytics.analytics.top_states.map((item) => ({
      state: item[0],
      transactions: item[1],
    }));

  return (
    <div style={{ padding: "25px" }}>

      <h1>📊 Customer Analytics Dashboard</h1>

      <br />

      <input
        type="number"
        placeholder="Enter Customer ID"
        value={customerId}
        onChange={(e) => setCustomerId(e.target.value)}
        style={{
          padding: "10px",
          width: "220px",
          marginRight: "10px",
        }}
      />

      <button
        onClick={analyzeCustomer}
        style={{
          padding: "10px 20px",
          cursor: "pointer",
        }}
      >
        Analyze
      </button>

      <br />
      <br />

      {loading && <h3>Loading...</h3>}

      {analytics && (
        <>
          {/* KPI Cards */}

          <div
            style={{
              display: "grid",
              gridTemplateColumns: "repeat(3,1fr)",
              gap: "20px",
              marginBottom: "30px",
            }}
          >
            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Total Transactions</h3>
              <h2>{analytics.analytics.total_transactions}</h2>
            </div>

            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Total Spent</h3>
              <h2>${analytics.analytics.total_spent}</h2>
            </div>

            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Average Transaction</h3>
              <h2>${analytics.analytics.average_transaction}</h2>
            </div>

            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Credit Score</h3>
              <h2>{analytics.analytics.credit_score}</h2>
            </div>

            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Cards Owned</h3>
              <h2>{analytics.analytics.cards_owned}</h2>
            </div>

            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Customer Segment</h3>
              <h2>{analytics.copilot.customer_profile.segment}</h2>
            </div>
          </div>

          {/* Charts */}

          <div
            style={{
              display: "grid",
              gridTemplateColumns: "1fr 1fr",
              gap: "30px",
            }}
          >
            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Transaction Type Distribution</h3>

              <ResponsiveContainer width="100%" height={320}>
                <PieChart>
                  <Pie
                    data={chipUsage}
                    dataKey="value"
                    nameKey="name"
                    outerRadius={110}
                    label
                  >
                    {chipUsage.map((entry, index) => (
                      <Cell
                        key={index}
                        fill={COLORS[index % COLORS.length]}
                      />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>

            <div
              style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
              }}
            >
              <h3>Top Spending States</h3>

              <ResponsiveContainer width="100%" height={320}>
                <BarChart data={topStates}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="state" />
                  <YAxis />
                  <Tooltip />
                  <Bar dataKey="transactions" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* AI Summary */}

          <div
            style={{
              marginTop: "30px",
              background: "#fff",
              padding: "20px",
              borderRadius: "10px",
            }}
          >
            <h2>🤖 AI Executive Summary</h2>

            <p>{analytics.copilot.executive_summary}</p>
          </div>
        </>
      )}
    </div>
  );
};

export default Analytics;