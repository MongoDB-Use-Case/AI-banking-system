import { useState } from "react";
import api from "../services/api";

const CustomerProfile = () => {
  const [customerId, setCustomerId] = useState("");
  const [customer, setCustomer] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchCustomer = async () => {
    if (!customerId) {
      alert("Please enter a Customer ID");
      return;
    }

    try {
      setLoading(true);

      const response = await api.get(`/customer/${customerId}`);

      console.log("========== API RESPONSE ==========");
      console.log(response.data);

      // Handle both response formats
      if (response.data.customer) {
        setCustomer(response.data.customer);
      } else {
        setCustomer(response.data);
      }

    } catch (error) {
      console.error(error);

      if (error.response) {
        alert(`Backend Error: ${error.response.status}`);
      } else if (error.request) {
        alert("No response received from backend.");
      } else {
        alert(error.message);
      }

      setCustomer(null);

    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Customer Profile</h2>

      <br />

      <input
        type="number"
        placeholder="Enter Customer ID"
        value={customerId}
        onChange={(e) => setCustomerId(e.target.value)}
        style={{
          padding: "8px",
          width: "220px"
        }}
      />

      <button
        onClick={fetchCustomer}
        style={{
          marginLeft: "10px",
          padding: "8px 15px"
        }}
      >
        Search
      </button>

      <br />
      <br />

      {loading && <h3>Loading...</h3>}

      {customer && (
        <div
          style={{
            background: "#fff",
            borderRadius: "10px",
            padding: "25px",
            width: "600px",
            boxShadow: "0 2px 10px rgba(0,0,0,0.15)"
          }}
        >
          <h2>Customer Details</h2>

          <hr />

          <p><b>ID:</b> {customer.id}</p>

          <p><b>Age:</b> {customer.current_age}</p>

          <p><b>Gender:</b> {customer.gender}</p>

          <p><b>Credit Score:</b> {customer.credit_score}</p>

          <p><b>Yearly Income:</b> {customer.yearly_income}</p>

          <p><b>Total Debt:</b> {customer.total_debt}</p>

          <p><b>Credit Cards:</b> {customer.num_credit_cards}</p>

          <p><b>Address:</b> {customer.address}</p>
        </div>
      )}
    </div>
  );
};

export default CustomerProfile;