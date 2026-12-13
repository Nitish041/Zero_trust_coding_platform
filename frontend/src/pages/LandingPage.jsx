import { Link, Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

const pillars = [
  {
    title: "Never trust.",
    copy: "Every user, access request, and code modification is treated as untrusted until verified."
  },
  {
    title: "Abstract logic.",
    copy: "Semantic analysis extracts meaningful program logic and control-flow behavior beyond surface syntax."
  },
  {
    title: "Detect anomalies.",
    copy: "AI-assisted control-flow analysis identifies suspicious patterns before changes move forward."
  }
];

const capabilities = [
  {
    title: "Secure authentication",
    copy: "Role-based access helps separate owners and collaborators while supporting continuous verification."
  },
  {
    title: "Semantic code analysis",
    copy: "Source code is interpreted through logical structure, program behavior, and execution movement."
  },
  {
    title: "AI-driven anomaly detection",
    copy: "Unusual control-flow patterns can be flagged as potential malicious or unexpected behavior."
  },
  {
    title: "Decentralized traceability",
    copy: "Transparent records improve code integrity, accountability, and tamper-resistant collaboration."
  }
];

export default function LandingPage() {
  const { user } = useAuth();

  if (user?.role === "owner") {
    return <Navigate to="/owner" replace />;
  }

  if (user?.role === "collaborator") {
    return <Navigate to="/collaborator" replace />;
  }

  return (
    <main className="landing-page">
      <header className="landing-nav" aria-label="Primary">
        <Link className="landing-mark" to="/">
          <strong>TrustFlow</strong>
        </Link>
        <nav>
          <a href="#journey">Start here</a>
          <a href="#platform">Platform</a>
          <a href="#access">Access</a>
          <Link to="/login">Login</Link>
        </nav>
      </header>

      <section className="landing-hero">
        <div className="landing-hero-copy">
          <p className="landing-kicker">Zero-trust collaborative coding</p>
          <h1>
            Welcome to
            <span>TrustFlow.</span>
          </h1>
          <p>
            A zero-trust decentralized collaborative coding framework for secure authentication,
            semantic logic abstraction, AI-based control-flow anomaly detection, and transparent
            code review.
          </p>
          <div className="landing-actions">
            <Link className="landing-button" to="/login">
              Start your journey
            </Link>
            <a className="landing-text-link" href="#journey">
              Learn more
            </a>
          </div>
        </div>
        <img
          className="landing-hero-image"
          src="/landing-hero-code-audit.png"
          alt=""
          aria-hidden="true"
        />
      </section>

      <section className="landing-section" id="journey">
        <div className="landing-section-heading">
          <p className="landing-kicker">Never trust, always verify</p>
          <h2>Secure every collaboration.</h2>
          <p>
            TrustFlow reduces implicit trust in shared development by verifying identity, access,
            and code behavior before collaborative changes are accepted.
          </p>
        </div>

        <div className="landing-pillars">
          {pillars.map((pillar, index) => (
            <article className="landing-pillar" key={pillar.title}>
              <span aria-hidden="true">{String(index + 1).padStart(2, "0")}</span>
              <h3>{pillar.title}</h3>
              <p>{pillar.copy}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="landing-band" id="platform">
        <div className="landing-band-copy">
          <p className="landing-kicker">Intelligent code security</p>
          <h2>Built for trustworthy software teams.</h2>
          <p>
            The framework brings together continuous verification, semantic program understanding,
            AI security intelligence, and decentralized activity records in one focused workflow.
          </p>
        </div>

        <div className="landing-capabilities">
          {capabilities.map((capability) => (
            <div key={capability.title}>
              <h3>{capability.title}</h3>
              <p>{capability.copy}</p>
            </div>
          ))}
        </div>

        <aside className="landing-access-card" id="access">
          <h2>Secure Collaboration. Intelligent Code. Zero Trust.</h2>
          <p>Enter the TrustFlow workspace to review, verify, and approve code with confidence.</p>
          <Link className="landing-button" to="/login">
            Get started
          </Link>
        </aside>
      </section>

      <footer className="landing-footer">
        <Link className="landing-mark" to="/">
          <strong>TrustFlow</strong>
        </Link>
        <p>Secure collaboration, intelligent code analysis, and zero-trust verification.</p>
        <Link to="/login">Open login</Link>
      </footer>
    </main>
  );
}
