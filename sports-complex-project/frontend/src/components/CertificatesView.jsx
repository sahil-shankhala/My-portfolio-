import React, { useState } from 'react';
import { sportsAPI } from '../api';
import confetti from 'canvas-confetti';
import {
  Award, CheckCircle, Search, Printer, X, ShieldCheck, Sparkles, ExternalLink
} from 'lucide-react';

export default function CertificatesView({ certificates, user, onRefresh }) {
  const [selectedCert, setSelectedCert] = useState(null);
  const [verifyCode, setVerifyCode] = useState('');
  const [verifyResult, setVerifyResult] = useState(null);
  const [verifying, setVerifying] = useState(false);

  const handleOpenCertificate = (cert) => {
    setSelectedCert(cert);
    confetti({ particleCount: 60, spread: 80, origin: { y: 0.6 } });
  };

  const handleVerify = async (e) => {
    e.preventDefault();
    if (!verifyCode.trim()) return;
    setVerifying(true);
    setVerifyResult(null);
    try {
      const res = await sportsAPI.verifyCertificate(verifyCode.trim());
      setVerifyResult(res.data);
      if (res.data?.verified) {
        confetti({ particleCount: 50, spread: 70, origin: { y: 0.7 } });
      }
    } catch (err) {
      setVerifyResult({ verified: false, message: 'Certificate verification failed or invalid ID.' });
    } finally {
      setVerifying(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Award color="var(--accent-warning)" size={26} /> Sports Certificates & Digital Merit Awards
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13 }}>
            Digitally verifiable collegiate certificates with unique security identification codes
          </p>
        </div>
      </div>

      {/* Online Verification Box */}
      <div className="card" style={{ background: 'linear-gradient(135deg, rgba(37, 99, 235, 0.05), rgba(16, 185, 129, 0.05))' }}>
        <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 8, display: 'flex', alignItems: 'center', gap: 8 }}>
          <ShieldCheck size={18} color="var(--accent-success)" /> Verify Official Certificate Authenticity
        </h3>
        <p style={{ fontSize: 12.5, color: 'var(--text-muted)', marginBottom: 14 }}>
          Enter the unique certificate serial number (e.g. <code>CERT-SPORTS-2026-9812</code>) to confirm its validity.
        </p>

        <form onSubmit={handleVerify} style={{ display: 'flex', gap: 10, maxWidth: 480 }}>
          <input
            type="text"
            placeholder="Enter Certificate Serial (e.g. CERT-SPORTS-2026-9812)"
            value={verifyCode}
            onChange={(e) => setVerifyCode(e.target.value)}
            style={{ flex: 1, fontFamily: 'var(--font-mono)' }}
          />
          <button type="submit" disabled={verifying} className="btn-primary">
            <Search size={15} /> {verifying ? 'Checking...' : 'Verify'}
          </button>
        </form>

        {verifyResult && (
          <div style={{
            marginTop: 14,
            padding: '12px 16px',
            borderRadius: 10,
            backgroundColor: verifyResult.verified ? 'var(--accent-success-subtle)' : 'var(--accent-danger-subtle)',
            border: `1px solid ${verifyResult.verified ? '#10b981' : '#ef4444'}`,
            fontSize: 13,
            fontWeight: 600,
          }}>
            {verifyResult.verified ? (
              <div style={{ color: 'var(--accent-success)' }}>
                ✅ <strong>VERIFIED OFFICIAL:</strong> Certificate awarded to{' '}
                <strong>{verifyResult.certificate?.player_name}</strong> for{' '}
                <em>{verifyResult.certificate?.achievement}</em> ({verifyResult.certificate?.event_name}).
              </div>
            ) : (
              <div style={{ color: 'var(--accent-danger)' }}>
                ❌ <strong>INVALID / NOT FOUND:</strong> The provided serial code does not match any certificate in our official registry.
              </div>
            )}
          </div>
        )}
      </div>

      {/* Certificates List Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 300px), 1fr))', gap: 20 }}>
        {certificates.map((cert) => (
          <div key={cert.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 12 }}>
                <span className="badge badge-completed">Official Merit</span>
                <span style={{ fontSize: 11, fontFamily: 'var(--font-mono)', color: 'var(--text-muted)' }}>
                  {cert.certificate_code}
                </span>
              </div>

              <h3 style={{ fontSize: 16, fontWeight: 800, marginBottom: 4 }}>{cert.title}</h3>
              <div style={{ fontSize: 13, color: 'var(--accent-primary)', fontWeight: 700, marginBottom: 8 }}>
                🏆 {cert.achievement}
              </div>

              <div style={{ fontSize: 12.5, color: 'var(--text-secondary)', display: 'flex', flexDirection: 'column', gap: 4, marginBottom: 14 }}>
                <div><strong>Recipient:</strong> {cert.player_name || 'Student Athlete'}</div>
                <div><strong>Event:</strong> {cert.event_name}</div>
                <div><strong>Issued:</strong> {cert.issue_date}</div>
              </div>
            </div>

            <button
              onClick={() => handleOpenCertificate(cert)}
              className="btn-primary"
              style={{ width: '100%', justifyContent: 'center' }}
            >
              <Award size={16} /> View & Print Certificate
            </button>
          </div>
        ))}
      </div>

      {/* Full Official Certificate Modal */}
      {selectedCert && (
        <div className="modal-overlay" onClick={() => setSelectedCert(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 820 }}>
            {/* Modal Controls Bar */}
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
              <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)' }}>
                Official University Certificate Preview
              </span>
              <div style={{ display: 'flex', gap: 10 }}>
                <button onClick={() => window.print()} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12 }}>
                  <Printer size={15} /> Print / Save as PDF
                </button>
                <button onClick={() => setSelectedCert(null)} style={{ color: 'var(--text-muted)' }}><X size={20} /></button>
              </div>
            </div>

            {/* Classical Certificate Frame */}
            <div className="certificate-frame">
              {/* Corner Ornaments */}
              <div style={{ fontSize: 12, letterSpacing: '0.25em', color: '#b45309', fontWeight: 900, marginBottom: 12 }}>
                ★ UNIVERSITY DIRECTORATE OF SPORTS & ATHLETICS ★
              </div>

              <h1 style={{ fontSize: 26, fontWeight: 900, color: '#1e3a8a', letterSpacing: '0.04em', marginBottom: 8 }}>
                {selectedCert.title}
              </h1>

              <div style={{ width: 140, height: 2, backgroundColor: '#b45309', margin: '0 auto 16px' }} />

              <p style={{ fontSize: 14, color: '#475569', fontStyle: 'italic', marginBottom: 12 }}>
                This is proudly presented and certified to
              </p>

              <h2 style={{ fontSize: 28, fontWeight: 900, color: '#0f172a', letterSpacing: '0.02em', marginBottom: 12, textDecoration: 'underline' }}>
                {selectedCert.player_name || 'Athlete Name'}
              </h2>

              <p style={{ fontSize: 14, color: '#334155', maxWidth: 540, margin: '0 auto 20px', lineHeight: 1.6 }}>
                for remarkable athletic dedication and securing <strong>{selectedCert.achievement}</strong> at the{' '}
                <strong>{selectedCert.event_name}</strong>.
              </p>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', alignItems: 'center', marginTop: 32, paddingTop: 20, borderTop: '1px dashed #cbd5e1' }}>
                <div>
                  <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, fontWeight: 700, color: '#1e3a8a' }}>
                    {selectedCert.issue_date}
                  </div>
                  <div style={{ fontSize: 11, color: '#64748b', textTransform: 'uppercase', marginTop: 2 }}>
                    Date of Issue
                  </div>
                </div>

                <div className="certificate-seal">
                  <span>OFFICIAL</span>
                  <span>SPORTS</span>
                  <span>SEAL</span>
                </div>

                <div>
                  <div style={{ fontSize: 12, fontWeight: 800, color: '#1e3a8a' }}>
                    {selectedCert.signed_by || 'Sports Director'}
                  </div>
                  <div style={{ fontSize: 11, color: '#64748b', textTransform: 'uppercase', marginTop: 2 }}>
                    Authorized Signatory
                  </div>
                </div>
              </div>

              <div style={{ marginTop: 20, fontSize: 10, color: '#94a3b8', fontFamily: 'var(--font-mono)' }}>
                Digital Verification ID: {selectedCert.certificate_code}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

