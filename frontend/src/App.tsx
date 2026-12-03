import { useEffect, useState } from "react";

type Alert = { category: string; drugs: string[]; severity: string; explanation: string;
  recommendation: string; needs_verification: boolean };

export default function App() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://localhost:8000/patients/DEMO-1/report")
      .then((r) => r.json())
      .then((d) => setAlerts(d.alerts))
      .catch(() => setError("Start the backend to load the report."));
  }, []);

  return (
    <main style={{ fontFamily: "sans-serif", maxWidth: 720, margin: "2rem auto", color: "#0b2545" }}>
      <h1>RxSentinel</h1>
      <p>Demo patient DEMO-1 (fictional data)</p>
      {error && <p>{error}</p>}
      {alerts.map((a, i) => (
        <section key={i} style={{ border: "1px solid #ccd", padding: 12, marginBottom: 8 }}>
          <strong>{a.severity}</strong> - {a.category}: {a.drugs.join(" + ")}
          <p>{a.explanation}. {a.recommendation}</p>
          {a.needs_verification && <em>Name match needs verification</em>}
        </section>
      ))}
      <small>Decision support only. Prescribing decisions must be made by a qualified clinician.</small>
    </main>
  );
}
