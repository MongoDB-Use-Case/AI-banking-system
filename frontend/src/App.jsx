import { Routes, Route } from "react-router-dom";

import Layout from "./components/Layout";

import Dashboard from "./pages/Dashboard";
import CustomerProfile from "./pages/CustomerProfile";
import Copilot from "./pages/Copilot";
import Recommendation from "./pages/Recommendation";
import Fraud from "./pages/Fraud";
import Chat from "./pages/Chat";
import Analytics from "./pages/Analytics";

function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/customer" element={<CustomerProfile />} />
        <Route path="/copilot" element={<Copilot />} />
        <Route path="/recommendation" element={<Recommendation />} />
        <Route path="/fraud" element={<Fraud />} />
        <Route path="/chat" element={<Chat />} />
        <Route path="/analytics" element={<Analytics />} />
      </Routes>
    </Layout>
  );
}

export default App;