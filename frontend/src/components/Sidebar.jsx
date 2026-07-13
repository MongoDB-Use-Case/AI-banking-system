import { Link } from "react-router-dom";
import {
  FaHome,
  FaUser,
  FaRobot,
  FaLightbulb,
  FaShieldAlt,
  FaComments,
  FaChartBar,
} from "react-icons/fa";

const Sidebar = () => {
  return (
    <div className="sidebar">
      <h2>🏦 AI Banking</h2>

      <nav>
        <Link to="/">
          <FaHome /> Dashboard
        </Link>

        <Link to="/customer">
          <FaUser /> Customer
        </Link>

        <Link to="/copilot">
          <FaRobot /> RM Copilot
        </Link>

        <Link to="/recommendation">
          <FaLightbulb /> Recommendation
        </Link>

        <Link to="/fraud">
          <FaShieldAlt /> Fraud
        </Link>

        <Link to="/chat">
          <FaComments /> AI Chat
        </Link>

        <Link to="/analytics">
          <FaChartBar /> Analytics
        </Link>
      </nav>
    </div>
  );
};

export default Sidebar;