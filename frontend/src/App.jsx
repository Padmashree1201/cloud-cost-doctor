import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [data, setData] = useState(null);

  useEffect(() => {
    axios
      .get("http://localhost:5001/dashboard")
      .then((res) => setData(res.data))
      .catch((err) => console.log(err));
  }, []);

  if (!data) {
    return <h1>Loading Cloud Cost Doctor...</h1>;
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>☁️ Autonomous Cloud Cost Doctor</h1>

      <h2>Current Spend: ${data.current_spend}</h2>
      <h2>Predicted Spend: ${data.predicted_spend}</h2>
      <h2>Potential Savings: ${data.potential_savings}</h2>

      <hr />

      <h2>Instances</h2>

      {data.instances.map((instance) => (
        <div key={instance.id}>
          <p>
            <b>{instance.name}</b> ({instance.status}) -
            ${instance.monthly_cost}/month
          </p>
        </div>
      ))}

      <hr />

      <h2>Recommendations</h2>

      {data.recommendations.map((rec, index) => (
        <div key={index}>
          <p>
            {rec.action} → {rec.resource}
          </p>
          <p>Savings: {rec.saving}</p>
        </div>
      ))}
    </div>
  );
}

export default App;