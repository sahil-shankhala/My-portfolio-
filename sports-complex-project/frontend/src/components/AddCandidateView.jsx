import React, { useState } from 'react';
import confetti from 'canvas-confetti';
import { authAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  UserPlus, Shield, User, Mail, Phone, Award, CheckCircle,
  AlertCircle, Sparkles, Activity, Heart, ArrowRight, RefreshCw, Eye
} from 'lucide-react';

export default function AddCandidateView({ sports, teams, players, user, onRefresh, setActiveTab }) {
  const [form, setForm] = useState({
    first_name: '',
    last_name: '',
    username: '',
    email: '',
    password: 'sports123',
    role: 'PLAYER',
    phone: '',
    emergency_contact: '',
    sport: sports[0]?.id || 1,
    team: teams[0]?.id || '',
    position: 'All-Rounder',
    jersey_number: 10,
    blood_group: 'O+',
    height_cm: 178,
    weight_kg: 70.0,
    fitness_score: 92,
    achievements: 'State trial qualifier & Varsity prospective',
    bio: 'Dedicated collegiate athlete enrolled under University Sports Directorate.',
    avatar_url: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=200&q=80',
  });

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState(null);
  const [error, setError] = useState(null);

  const isAdmin = user && user.role === 'ADMIN';

  // Preset avatar choices
  const sampleAvatars = [
    { label: 'Athlete 1', url: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=200&q=80' },
    { label: 'Athlete 2', url: 'https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?auto=format&fit=crop&w=200&q=80' },
    { label: 'Athlete 3', url: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=200&q=80' },
    { label: 'Coach 1', url: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=200&q=80' },
    { label: 'Admin 1', url: 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=200&q=80' },
  ];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage(null);
    setError(null);

    try {
      const res = await authAPI.addCandidate(form);
      setMessage(res.data.message || 'Candidate successfully registered in the system!');
      confetti({ particleCount: 90, spread: 80, origin: { y: 0.6 } });
      onRefresh();

      // Reset main fields
      setForm((prev) => ({
        ...prev,
        first_name: '',
        last_name: '',
        username: '',
        email: '',
        phone: '',
        emergency_contact: '',
        achievements: 'Varsity prospective',
      }));
    } catch (err) {
      const errMsg = err.response?.data?.error || err.response?.data?.detail || 'Failed to register candidate. Please verify username and details.';
      setError(errMsg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 26, maxWidth: 1100, margin: '0 auto' }}>
      {/* Header Banner */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 14 }}>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 4 }}>
            <span className="badge badge-upcoming" style={{ fontSize: 11, background: 'rgba(37, 99, 235, 0.15)', color: 'var(--accent-primary)' }}>
              ADMIN PRIVILEGE PORTAL
            </span>
          </div>
          <h2 style={{ fontSize: 26, fontWeight: 900, display: 'flex', alignItems: 'center', gap: 10 }}>
            <UserPlus color="var(--accent-primary)" size={28} /> Add New Candidate
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13.5 }}>
            Official athlete enrollment, coach onboarding, and sports personnel registration portal
          </p>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <div style={{
            padding: '8px 14px',
            borderRadius: 12,
            backgroundColor: 'var(--bg-card-subtle)',
            border: '1px solid var(--border-color)',
            fontSize: 12,
            fontWeight: 700,
            display: 'flex',
            alignItems: 'center',
            gap: 6
          }}>
            <Shield size={16} color="var(--accent-primary)" />
            <span>Authorized: <strong>{user?.full_name || 'Administrator'}</strong> ({user?.role})</span>
          </div>
        </div>
      </div>

      {/* Admin Notice if not admin */}
      {!isAdmin && (
        <div style={{
          backgroundColor: 'var(--accent-warning-subtle)',
          border: '1px solid var(--accent-warning)',
          padding: '12px 18px',
          borderRadius: 12,
          fontSize: 13,
          fontWeight: 600,
          color: 'var(--text-primary)',
          display: 'flex',
          alignItems: 'center',
          gap: 10
        }}>
          <AlertCircle size={20} color="#f59e0b" />
          <div>
            <strong>Notice:</strong> Currently in preview mode. For full administrative enrollment rights, switch to <strong>Admin role</strong> using the top search/switch bar.
          </div>
        </div>
      )}

      {/* Feedback Messages */}
      {message && (
        <div style={{
          backgroundColor: 'var(--accent-success-subtle)',
          border: '1px solid #10b981',
          padding: '14px 20px',
          borderRadius: 14,
          fontSize: 14,
          fontWeight: 700,
          color: 'var(--accent-success)',
          display: 'flex',
          alignItems: 'center',
          gap: 12
        }}>
          <CheckCircle size={22} color="#10b981" />
          <div>{message}</div>
        </div>
      )}

      {error && (
        <div style={{
          backgroundColor: 'var(--accent-danger-subtle)',
          border: '1px solid #ef4444',
          padding: '14px 20px',
          borderRadius: 14,
          fontSize: 14,
          fontWeight: 700,
          color: 'var(--accent-danger)',
          display: 'flex',
          alignItems: 'center',
          gap: 12
        }}>
          <AlertCircle size={22} color="#ef4444" />
          <div>{error}</div>
        </div>
      )}

      {/* Main Form Card */}
      <div className="card" style={{ padding: 28, borderRadius: 20 }}>
        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
          
          {/* SECTION 1: ROLE SELECTION */}
          <div>
            <label style={{ fontSize: 13, fontWeight: 800, textTransform: 'uppercase', color: 'var(--text-muted)', letterSpacing: '0.04em', display: 'block', marginBottom: 12 }}>
              1. Candidate Role Designation
            </label>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: 12 }}>
              {[
                { id: 'PLAYER', title: 'Athlete / Player', desc: 'Competes in sports tournaments & practice', icon: '🏃' },
                { id: 'COACH', title: 'Coach / Trainer', desc: 'Directs drills, strategy & marks attendance', icon: '📋' },
                { id: 'ORGANIZER', title: 'Event Organizer', desc: 'Schedules fixtures & oversees leagues', icon: '🎯' },
                { id: 'ADMIN', title: 'Sports Administrator', desc: 'Full facilities & gear authorization', icon: '👑' },
              ].map((r) => {
                const isSelected = form.role === r.id;
                return (
                  <div
                    key={r.id}
                    onClick={() => setForm({ ...form, role: r.id })}
                    style={{
                      padding: '14px',
                      borderRadius: 14,
                      border: `2px solid ${isSelected ? 'var(--accent-primary)' : 'var(--border-color)'}`,
                      backgroundColor: isSelected ? 'var(--accent-primary-subtle)' : 'var(--bg-card-subtle)',
                      cursor: 'pointer',
                      transition: 'all 0.2s ease',
                      textAlign: 'left'
                    }}
                  >
                    <div style={{ fontSize: 24, marginBottom: 6 }}>{r.icon}</div>
                    <div style={{ fontWeight: 800, fontSize: 14, color: isSelected ? 'var(--accent-primary)' : 'var(--text-primary)' }}>
                      {r.title}
                    </div>
                    <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 4 }}>
                      {r.desc}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          <div style={{ height: 1, backgroundColor: 'var(--border-color)' }} />

          {/* SECTION 2: IDENTITY & LOGIN DETAILS */}
          <div>
            <label style={{ fontSize: 13, fontWeight: 800, textTransform: 'uppercase', color: 'var(--text-muted)', letterSpacing: '0.04em', display: 'block', marginBottom: 12 }}>
              2. Personal Identity & Credentials
            </label>
            
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: 16 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>First Name *</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Vikram"
                  value={form.first_name}
                  onChange={(e) => setForm({ ...form, first_name: e.target.value })}
                  style={{ width: '100%', marginTop: 4 }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Last Name *</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Rathore"
                  value={form.last_name}
                  onChange={(e) => setForm({ ...form, last_name: e.target.value })}
                  style={{ width: '100%', marginTop: 4 }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Username (Unique Login ID) *</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. vikram_player"
                  value={form.username}
                  onChange={(e) => setForm({ ...form, username: e.target.value.toLowerCase().replace(/\s+/g, '_') })}
                  style={{ width: '100%', marginTop: 4, fontFamily: 'var(--font-mono)' }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Temporary Password *</label>
                <input
                  type="text"
                  required
                  value={form.password}
                  onChange={(e) => setForm({ ...form, password: e.target.value })}
                  style={{ width: '100%', marginTop: 4, fontFamily: 'var(--font-mono)' }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Official Email</label>
                <input
                  type="email"
                  placeholder="vikram@sportscomplex.edu"
                  value={form.email}
                  onChange={(e) => setForm({ ...form, email: e.target.value })}
                  style={{ width: '100%', marginTop: 4 }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Primary Phone Number</label>
                <input
                  type="text"
                  placeholder="+91 98765 00000"
                  value={form.phone}
                  onChange={(e) => setForm({ ...form, phone: e.target.value })}
                  style={{ width: '100%', marginTop: 4 }}
                />
              </div>
            </div>
          </div>

          {/* SECTION 3: ATHLETE SPECIFIC PERFORMANCE & PHYSICAL DATA (IF PLAYER) */}
          {form.role === 'PLAYER' && (
            <>
              <div style={{ height: 1, backgroundColor: 'var(--border-color)' }} />
              <div>
                <label style={{ fontSize: 13, fontWeight: 800, textTransform: 'uppercase', color: 'var(--text-muted)', letterSpacing: '0.04em', display: 'block', marginBottom: 12 }}>
                  3. Athlete Sports Assignment & Physical Metrics
                </label>

                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 16 }}>
                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Primary Sport</label>
                    <select
                      value={form.sport}
                      onChange={(e) => setForm({ ...form, sport: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    >
                      {sports.map((s) => (
                        <option key={s.id} value={s.id}>{s.name} ({s.category})</option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Assigned Team / Squad</label>
                    <select
                      value={form.team}
                      onChange={(e) => setForm({ ...form, team: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    >
                      <option value="">-- No Assigned Team (Free Agent) --</option>
                      {teams.map((t) => (
                        <option key={t.id} value={t.id}>{t.name} ({t.sport_name})</option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Playing Position / Role</label>
                    <input
                      type="text"
                      placeholder="e.g. Opening Batsman, Striker, Point Guard"
                      value={form.position}
                      onChange={(e) => setForm({ ...form, position: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Jersey Number</label>
                    <input
                      type="number"
                      min="1"
                      max="99"
                      value={form.jersey_number}
                      onChange={(e) => setForm({ ...form, jersey_number: parseInt(e.target.value) || 1 })}
                      style={{ width: '100%', marginTop: 4, fontFamily: 'var(--font-mono)' }}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Blood Group</label>
                    <select
                      value={form.blood_group}
                      onChange={(e) => setForm({ ...form, blood_group: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    >
                      <option value="A+">A+</option>
                      <option value="A-">A-</option>
                      <option value="B+">B+</option>
                      <option value="B-">B-</option>
                      <option value="O+">O+</option>
                      <option value="O-">O-</option>
                      <option value="AB+">AB+</option>
                      <option value="AB-">AB-</option>
                    </select>
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Height (cm)</label>
                    <input
                      type="number"
                      value={form.height_cm}
                      onChange={(e) => setForm({ ...form, height_cm: parseInt(e.target.value) || 170 })}
                      style={{ width: '100%', marginTop: 4 }}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Weight (kg)</label>
                    <input
                      type="number"
                      step="0.5"
                      value={form.weight_kg}
                      onChange={(e) => setForm({ ...form, weight_kg: parseFloat(e.target.value) || 65.0 })}
                      style={{ width: '100%', marginTop: 4 }}
                    />
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)', display: 'flex', justifyContent: 'space-between' }}>
                      <span>Fitness Index</span>
                      <span style={{ color: 'var(--accent-success)', fontWeight: 800 }}>{form.fitness_score}%</span>
                    </label>
                    <input
                      type="range"
                      min="50"
                      max="100"
                      value={form.fitness_score}
                      onChange={(e) => setForm({ ...form, fitness_score: parseInt(e.target.value) || 85 })}
                      style={{ width: '100%', marginTop: 10 }}
                    />
                  </div>
                </div>

                <div style={{ marginTop: 16 }}>
                  <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-secondary)' }}>Initial Honors & Accolades</label>
                  <input
                    type="text"
                    placeholder="e.g. District Inter-School Gold Medalist, Campus Trials Top Scorer"
                    value={form.achievements}
                    onChange={(e) => setForm({ ...form, achievements: e.target.value })}
                    style={{ width: '100%', marginTop: 4 }}
                  />
                </div>
              </div>
            </>
          )}

          {/* SECTION 4: AVATAR SELECTION */}
          <div style={{ height: 1, backgroundColor: 'var(--border-color)' }} />
          <div>
            <label style={{ fontSize: 13, fontWeight: 800, textTransform: 'uppercase', color: 'var(--text-muted)', letterSpacing: '0.04em', display: 'block', marginBottom: 12 }}>
              4. Profile Photo Selection
            </label>
            <div style={{ display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap' }}>
              {sampleAvatars.map((av, idx) => {
                const isSelected = form.avatar_url === av.url;
                return (
                  <img
                    key={idx}
                    src={av.url}
                    alt={av.label}
                    onClick={() => setForm({ ...form, avatar_url: av.url })}
                    onError={(e) => handleImageFallback(e, 'athlete', 'AV')}
                    style={{
                      width: 52,
                      height: 52,
                      borderRadius: '50%',
                      objectFit: 'cover',
                      cursor: 'pointer',
                      border: isSelected ? '3px solid var(--accent-primary)' : '2px solid var(--border-color)',
                      transform: isSelected ? 'scale(1.12)' : 'none',
                      transition: 'all 0.2s ease'
                    }}
                    title={av.label}
                  />
                );
              })}
              <input
                type="text"
                placeholder="Or paste custom image URL..."
                value={form.avatar_url}
                onChange={(e) => setForm({ ...form, avatar_url: e.target.value })}
                style={{ flex: '1 1 240px', fontSize: 12.5 }}
              />
            </div>
          </div>

          {/* SUBMIT BUTTON */}
          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 12, marginTop: 10 }}>
            <button
              type="submit"
              disabled={loading}
              className="btn-primary"
              style={{ padding: '12px 28px', fontSize: 14, fontWeight: 800, borderRadius: 12 }}
            >
              <UserPlus size={18} />
              {loading ? 'Enrolling Candidate...' : 'Confirm & Register New Candidate'}
            </button>
          </div>
        </form>
      </div>

      {/* SECTION 5: CURRENTLY ENROLLED CANDIDATES DIRECTORY */}
      <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
        <div style={{ padding: '18px 24px', borderBottom: '1px solid var(--border-color)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10 }}>
          <div>
            <h3 style={{ fontSize: 16, fontWeight: 800 }}>Enrolled Athletes & Staff Registry</h3>
            <p style={{ fontSize: 12, color: 'var(--text-muted)' }}>Real-time listing of athletes currently registered in the database</p>
          </div>
          <button onClick={() => setActiveTab('players')} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12 }}>
            <Eye size={14} /> View Athlete Analytics →
          </button>
        </div>

        <div className="table-responsive" style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13.5 }}>
            <thead>
              <tr style={{ backgroundColor: 'var(--bg-card-subtle)', borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)', fontSize: 11.5, textTransform: 'uppercase' }}>
                <th style={{ padding: '12px 20px' }}>Athlete / Candidate</th>
                <th style={{ padding: '12px 16px' }}>Sport</th>
                <th style={{ padding: '12px 16px' }}>Team</th>
                <th style={{ padding: '12px 16px' }}>Position</th>
                <th style={{ padding: '12px 16px' }}>Fitness Index</th>
                <th style={{ padding: '12px 20px', textAlign: 'center' }}>Jersey</th>
              </tr>
            </thead>
            <tbody>
              {players.map((p) => {
                const fullName = p.user_info?.full_name || p.user_info?.username || 'Athlete';
                return (
                  <tr key={p.id} style={{ borderBottom: '1px solid var(--border-color)' }}>
                    <td style={{ padding: '14px 20px', display: 'flex', alignItems: 'center', gap: 12 }}>
                      <img
                        src={p.user_info?.profile?.avatar_url || 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=150&q=80'}
                        alt=""
                        onError={(e) => handleImageFallback(e, 'athlete', fullName.substring(0, 2).toUpperCase())}
                        style={{ width: 38, height: 38, borderRadius: '50%', objectFit: 'cover', border: '2px solid var(--accent-primary)' }}
                      />
                      <div>
                        <div style={{ fontWeight: 800 }}>{fullName}</div>
                        <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>@{p.user_info?.username}</div>
                      </div>
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <span className="badge badge-upcoming" style={{ fontSize: 11 }}>{p.sport_name || 'Multi-Sport'}</span>
                    </td>
                    <td style={{ padding: '14px 16px', fontWeight: 600 }}>
                      {p.team_name || 'Academy Roster'}
                    </td>
                    <td style={{ padding: '14px 16px', color: 'var(--text-secondary)' }}>
                      {p.position}
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <span style={{ fontWeight: 800, fontFamily: 'var(--font-mono)', color: p.fitness_score > 85 ? 'var(--accent-success)' : 'var(--accent-warning)' }}>
                        {p.fitness_score}%
                      </span>
                    </td>
                    <td style={{ padding: '14px 20px', textAlign: 'center' }}>
                      <span style={{
                        padding: '4px 10px',
                        borderRadius: 8,
                        backgroundColor: 'var(--accent-primary-subtle)',
                        color: 'var(--accent-primary)',
                        fontFamily: 'var(--font-mono)',
                        fontWeight: 900,
                        fontSize: 12
                      }}>
                        #{p.jersey_number}
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

