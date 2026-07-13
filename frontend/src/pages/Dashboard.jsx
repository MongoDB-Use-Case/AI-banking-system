import { Link } from "react-router-dom";

const cardStyle = {
  background: "#ffffff",
  borderRadius: "12px",
  padding: "20px",
  boxShadow: "0 2px 10px rgba(0,0,0,0.1)",
  textDecoration: "none",
  color: "#000",
  transition: "0.3s",
};

const Dashboard = () => {
  return (
    <div style={{ padding: "20px" }}>
      <h1> AI Banking Platform</h1>

      <p style={{ color: "gray", marginBottom: "30px" }}>
        Welcome to the AI Banking Relationship Manager Dashboard
      </p>

      {/* Statistics */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(4,1fr)",
          gap: "20px",
          marginBottom: "40px",
        }}
      >
        <div style={cardStyle}>
          <h2></h2>
          <h3>Customers</h3>
          <h1>250</h1>
        </div>

        <div style={cardStyle}>
          <h2></h2>
          <h3>Cards</h3>
          <h1>781</h1>
        </div>

        <div style={cardStyle}>
          <h2></h2>
          <h3>Transactions</h3>
          <h1>2.66M</h1>
        </div>

        <div style={cardStyle}>
          <h2></h2>
          <h3>AI Modules</h3>
          <h1>5</h1>
        </div>
      </div>

      <h2>AI Banking Modules</h2>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(2,1fr)",
          gap: "20px",
        }}
      >
        <Link to="/customer" style={cardStyle}>
          <h2>Customer Profile</h2>
          <p>Search and view complete customer information.</p>
        </Link>

        <Link to="/copilot" style={cardStyle}>
          <h2>RM Copilot</h2>
          <p>AI-generated customer insights and RM actions.</p>
        </Link>

        <Link to="/recommendation" style={cardStyle}>
          <h2>Product Recommendation</h2>
          <p>View personalized banking product recommendations.</p>
        </Link>

        <Link to="/fraud" style={cardStyle}>
          <h2>Fraud Insights</h2>
          <p>Analyze fraud risk and recommended actions.</p>
        </Link>

        <Link to="/chat" style={cardStyle}>
          <h2>AI Banking Assistant</h2>
          <p>Ask banking questions in natural language.</p>
        </Link>

        <Link to="/analytics" style={cardStyle}>
          <h2>Analytics Dashboard</h2>
          <p>View charts and banking analytics.</p>
        </Link>
      </div>
    </div>
  );
};

export default Dashboard;