import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [experience, setExperience] = useState("");
  const [predictedSalary, setPredictedSalary] = useState("");

  const handleclick = async () => {
    try {
      const response = await axios.post(
        "http://localhost:5000/api/predict",
        {
          experience: Number(experience),
        }
      );

      setPredictedSalary(
        response.data.predictedSalary
      );

    } catch (error) {
      console.error(error);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>Salary Predictor</h1>

        <input
          type="number"
          placeholder="Enter years of experience"
          value={experience}
          onChange={(e) =>
            setExperience(e.target.value)
          }
        />

        <button onClick={handleclick}>
          Predict
        </button>

        <h5>
          Predicted Salary: ₹{predictedSalary}
        </h5>
      </div>
    </div>
  );
}

export default App;