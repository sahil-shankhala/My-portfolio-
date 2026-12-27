import React, { useState } from 'react';
import { Smartphone, Copy, Check, QrCode, Wifi, X, ChevronDown, ChevronUp, Sparkles, ExternalLink } from 'lucide-react';

export default function MobileAppSection({ isOpen, onToggle, onClose }) {
  const [copied, setCopied] = useState(false);

  // Dynamic host: uses computer's Wi-Fi network IP so mobile phone can scan and open directly over Wi-Fi
  const host = typeof window !== 'undefined' && window.location.hostname !== 'localhost' && window.location.hostname !== '127.0.0.1'
    ? window.location.hostname
    : '192.168.1.87';

  const mobileUrl = `http://${host}:5173`;
  const qrImageUrl = `https://api.qrserver.com/v1/create-qr-code/?size=240x240&data=${encodeURIComponent(mobileUrl)}`;

  const handleCopy = () => {
    navigator.clipboard.writeText(mobileUrl);
    setCopied(true);
    setTimeout(() => setCopied(false), 2500);
  };

  return (
    <section
      id="mobile-app-section"
      style={{
        marginTop: 36,
        marginBottom: 20,
        transition: 'all 0.3s ease',
      }}
    >
      {!isOpen ? (
        /* Collapsed Bar: One-time click to open */
        <div
          onClick={onToggle}
          style={{
            background: 'linear-gradient(135deg, rgba(37, 99, 235, 0.08), rgba(124, 58, 237, 0.05))',
            border: '1.5px dashed var(--accent-primary, #2563eb)',
            borderRadius: 16,
            padding: '16px 22px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            cursor: 'pointer',
            boxShadow: 'var(--shadow-sm, 0 1px 3px rgba(0,0,0,0.05))',
            flexWrap: 'wrap',
            gap: 12,
          }}
          onMouseEnter={(e) => e.currentTarget.style.backgroundColor = 'var(--bg-card-hover, rgba(37,99,235,0.12))'}
          onMouseLeave={(e) => e.currentTarget.style.backgroundColor = ''}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            <div style={{
              width: 40,
              height: 40,
              borderRadius: 10,
              backgroundColor: 'var(--accent-primary, #2563eb)',
              color: '#ffffff',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              flexShrink: 0,
            }}>
              <Smartphone size={22} />
            </div>
            <div>
              <div style={{ fontSize: 15, fontWeight: 800, color: 'var(--text-primary)' }}>
                📱 Mobile Phone App & QR Scanner Box
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
                Click once to reveal instant QR code and Wi-Fi connection link for smartphones
              </div>
            </div>
          </div>

          <button
            onClick={(e) => { e.stopPropagation(); onToggle(); }}
            className="btn-primary"
            style={{ padding: '8px 16px', fontSize: 12.5, gap: 6, borderRadius: 10 }}
          >
            <span>Show QR & App Instructions</span>
            <ChevronDown size={16} />
          </button>
        </div>
      ) : (
        /* Expanded Card: Includes full QR Code, Copy link, and prominent CLOSE/REMOVE option */
        <div
          style={{
            background: 'linear-gradient(135deg, rgba(37, 99, 235, 0.08), rgba(124, 58, 237, 0.05))',
            border: '1.5px solid var(--border-color, #cbd5e1)',
            borderRadius: 20,
            padding: '24px 20px',
            boxShadow: 'var(--shadow-md, 0 4px 6px -1px rgba(0,0,0,0.06))',
            position: 'relative',
          }}
        >
          {/* Top Bar with One-Click Close / Hide Button */}
          <div style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            borderBottom: '1px solid var(--border-color, #cbd5e1)',
            paddingBottom: 14,
            marginBottom: 18,
            flexWrap: 'wrap',
            gap: 10,
          }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
              <span style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: 6,
                background: '#eff6ff',
                color: '#1d4ed8',
                padding: '4px 12px',
                borderRadius: 20,
                fontSize: 11.5,
                fontWeight: 800,
                border: '1px solid #bfdbfe',
                textTransform: 'uppercase',
              }}>
                <Smartphone size={14} /> Mobile App & PWA
              </span>
              <span style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: 4,
                fontSize: 12,
                color: 'var(--text-muted, #64748b)',
                fontWeight: 600,
              }}>
                <Wifi size={13} color="#10b981" /> Same Wi-Fi / Hotspot
              </span>
            </div>

            {/* Remove / Hide QR Button */}
            <button
              onClick={onClose}
              className="btn-secondary"
              style={{
                padding: '6px 14px',
                fontSize: 12,
                fontWeight: 800,
                color: 'var(--accent-danger, #ef4444)',
                borderColor: 'var(--accent-danger, #ef4444)',
                gap: 6,
                borderRadius: 10,
              }}
              title="Close and hide QR code box"
            >
              <X size={15} />
              <span>Hide / Close QR Box</span>
            </button>
          </div>

          <div style={{
            display: 'flex',
            flexWrap: 'wrap',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 24,
          }}>
            {/* Left Column: Information, Direct Link, Step-by-Step Instructions */}
            <div style={{ flex: '1 1 340px', minWidth: 280 }}>
              <h2 style={{
                fontSize: 'clamp(20px, 4vw, 24px)',
                fontWeight: 900,
                color: 'var(--text-primary, #0f172a)',
                margin: '0 0 8px 0',
                letterSpacing: '-0.02em',
              }}>
                📱 Open & Install on Your Mobile Phone
              </h2>

              <p style={{
                fontSize: 13.5,
                color: 'var(--text-secondary, #475569)',
                lineHeight: 1.6,
                margin: '0 0 16px 0',
              }}>
                Scan the QR code with your smartphone camera or open the link directly in Chrome / Safari.
                No app store download needed — it installs instantly on your phone's home screen!
              </p>

              {/* Direct Link Box with 1-Click Copy */}
              <div style={{
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                background: 'var(--bg-card, #ffffff)',
                border: '1.5px solid var(--border-color, #cbd5e1)',
                padding: '10px 14px',
                borderRadius: 12,
                marginBottom: 16,
                gap: 10,
                flexWrap: 'wrap',
              }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 8, overflow: 'hidden' }}>
                  <span style={{ fontSize: 13, color: '#64748b', fontWeight: 700 }}>Direct URL:</span>
                  <a
                    href={mobileUrl}
                    target="_blank"
                    rel="noreferrer"
                    style={{
                      fontFamily: 'var(--font-mono, monospace)',
                      fontSize: 13.5,
                      fontWeight: 800,
                      color: 'var(--accent-primary, #2563eb)',
                      textDecoration: 'none',
                      wordBreak: 'break-all',
                    }}
                  >
                    {mobileUrl}
                  </a>
                </div>

                <button
                  onClick={handleCopy}
                  style={{
                    display: 'inline-flex',
                    alignItems: 'center',
                    gap: 6,
                    padding: '8px 14px',
                    borderRadius: 8,
                    fontSize: 12.5,
                    fontWeight: 700,
                    backgroundColor: copied ? '#10b981' : 'var(--accent-primary, #2563eb)',
                    color: '#ffffff',
                    border: 'none',
                    cursor: 'pointer',
                    transition: 'background-color 0.2s',
                  }}
                  title="Copy link to clipboard"
                >
                  {copied ? <Check size={14} /> : <Copy size={14} />}
                  <span>{copied ? 'Copied!' : 'Copy Link'}</span>
                </button>
              </div>

              {/* Step-by-Step Instructions */}
              <div style={{
                display: 'grid',
                gridTemplateColumns: 'repeat(auto-fit, minmax(130px, 1fr))',
                gap: 10,
                fontSize: 12,
                color: 'var(--text-secondary, #475569)',
              }}>
                <div style={{
                  padding: '10px',
                  background: 'var(--bg-card, #ffffff)',
                  borderRadius: 10,
                  border: '1px solid var(--border-color, #e2e8f0)',
                }}>
                  <div style={{ fontWeight: 800, color: 'var(--text-primary)', marginBottom: 2 }}>1. Connect Wi-Fi</div>
                  <div>Phone aur laptop ko same Wi-Fi par rakhein.</div>
                </div>
                <div style={{
                  padding: '10px',
                  background: 'var(--bg-card, #ffffff)',
                  borderRadius: 10,
                  border: '1px solid var(--border-color, #e2e8f0)',
                }}>
                  <div style={{ fontWeight: 800, color: 'var(--text-primary)', marginBottom: 2 }}>2. Scan QR</div>
                  <div>Phone camera ya Google Lens se QR scan karein.</div>
                </div>
                <div style={{
                  padding: '10px',
                  background: 'var(--bg-card, #ffffff)',
                  borderRadius: 10,
                  border: '1px solid var(--border-color, #e2e8f0)',
                }}>
                  <div style={{ fontWeight: 800, color: 'var(--text-primary)', marginBottom: 2 }}>3. Add to Home</div>
                  <div>Browser menu se "Add to Home Screen" karein!</div>
                </div>
              </div>
            </div>

            {/* Right Column: QR Code Visual Box */}
            <div style={{
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              justifyContent: 'center',
              backgroundColor: '#ffffff',
              padding: '18px',
              borderRadius: 20,
              boxShadow: '0 8px 24px rgba(37, 99, 235, 0.12)',
              border: '2px solid #93c5fd',
              flexShrink: 0,
              minWidth: 240,
            }}>
              <div style={{
                position: 'relative',
                padding: '8px',
                borderRadius: 14,
                backgroundColor: '#ffffff',
              }}>
                <img
                  src={qrImageUrl}
                  alt={`QR Code for ${mobileUrl}`}
                  style={{
                    width: 200,
                    height: 200,
                    display: 'block',
                    borderRadius: 8,
                  }}
                />
              </div>

              <div style={{
                marginTop: 10,
                textAlign: 'center',
              }}>
                <div style={{
                  fontSize: 12.5,
                  fontWeight: 800,
                  color: '#1e293b',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  gap: 6,
                }}>
                  <QrCode size={14} color="#2563eb" />
                  <span>Scan with Smartphone</span>
                </div>
                <div style={{
                  fontSize: 11,
                  fontFamily: 'var(--font-mono, monospace)',
                  color: '#2563eb',
                  fontWeight: 700,
                  marginTop: 2,
                }}>
                  {mobileUrl}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
