import { useState } from "react";

function App() {
  const [transcript, setTranscript] = useState([]);
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchPlan = async () => {
    setLoading(true);

    const transcriptRes = await fetch("http://127.0.0.1:8000/transcript");
    const transcriptData = await transcriptRes.json();

    const planRes = await fetch("http://127.0.0.1:8000/plan");
    const planData = await planRes.json();

    setTranscript(transcriptData.segments);
    setPlan(planData);
    setLoading(false);
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h1>Smart B-Roll Inserter</h1>
      <p>Generate B-roll insertion plan from A-roll video</p>

      <button onClick={fetchPlan} disabled={loading}>
        {loading ? "Generating..." : "Generate Plan"}
      </button>

      {transcript.length > 0 && (
        <>
          <h2>Transcript</h2>
          <ul>
            {transcript.map((seg, index) => (
              <li key={index}>
                <strong>
                  {seg.start.toFixed(1)}s - {seg.end.toFixed(1)}s:
                </strong>{" "}
                {seg.text}
              </li>
            ))}
          </ul>
        </>
      )}

      {plan && (
        <>
          <h2>B-Roll Timeline Plan</h2>
          <pre
            style={{
              backgroundColor: "#111827", // dark slate
              color: "#e5e7eb", // light text
              padding: "16px",
              borderRadius: "8px",
              maxHeight: "300px",
              overflowY: "auto",
              fontSize: "14px",
            }}
          >
            {JSON.stringify(plan, null, 2)}
          </pre>
        </>
      )}
    </div>
  );
}

export default App;
