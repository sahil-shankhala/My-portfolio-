import React, { useState, useEffect } from 'react';
import { authAPI, sportsAPI } from '../api';
import {
  Lock, User, Mail, Phone, X, Building2, UserCheck
} from 'lucide-react';

export default function LoginModal({ isOpen, onClose, onLoginSuccess }) {
  const [isRegister, setIsRegister] = useState(false);
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  // Registration fields
  const [role, setRole] = useState('PLAYER'); // 'PLAYER' | 'COACH' | 'ORGANIZER'
  const [email, setEmail] = useState('');
  const [firstName, setFirstName] = useState('');
  const [lastName, setLastName] = useState('');
  const [phone, setPhone] = useState('');

  // Coach-specific field
  const [specialization, setSpecialization] = useState('Cricket & Tactical Conditioning');

  // Organization-specific fields
  const [organizationName, setOrganizationName] = useState('');
  const [sportId, setSportId] = useState('');
  const [teamName, setTeamName] = useState('');

  const [sportsList, setSportsList] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // Fetch sports list for organization/coach role selection
  useEffect(() => {
    if (isOpen) {
      sportsAPI.getSports()
        .then(res => {
          if (Array.isArray(res.data)) {
            setSportsList(res.data);
            if (res.data.length > 0 && !sportId) {
              setSportId(res.data[0].id);
            }
          }
        })
        .catch(() => {});
    }
  }, [isOpen]);

  if (!isOpen) return null;

  const handleLogin = async (u, p) => {
    setLoading(true);
    setError('');

    const targetUser = (u !== undefined ? u : username).trim();
    const targetPass = p !== undefined ? p : password;

    if (!targetUser || !targetPass) {
      setError('Please enter both username and password.');
      setLoading(false);
      return;
    }

    try {
      const res = await authAPI.login(targetUser, targetPass);
      localStorage.setItem('sports_token', res.data.access);
      if (res.data.refresh) {
        localStorage.setItem('sports_refresh', res.data.refresh);
      }
      localStorage.setItem('sports_user', JSON.stringify(res.data.user));
      onLoginSuccess(res.data.user);
      onClose();
    } catch (err) {
      const msg = err.response?.data?.detail || err.response?.data?.error || 'Invalid username or password. Please verify credentials.';
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  const handleRegister = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    const trimmedUsername = username.trim();
    if (!trimmedUsername || !password) {
      setError('Username and password are required.');
      setLoading(false);
      return;
    }

    if (role === 'ORGANIZER' && !organizationName.trim()) {
      setError('Organization name is required.');
      setLoading(false);
      return;
    }

    try {
      const payload = {
        username: trimmedUsername,
        email: email.trim(),
        password,
        first_name: firstName.trim(),
        last_name: lastName.trim(),
        phone: phone.trim(),
        role: role,
      };

      if (role === 'COACH') {
        payload.specialization = specialization.trim();
      } else if (role === 'ORGANIZER') {
        payload.organization_name = organizationName.trim();
        if (sportId) payload.sport = parseInt(sportId);
        if (teamName.trim()) payload.team_name = teamName.trim();
      }

      await authAPI.register(payload);
      // User registered successfully: log in immediately with exact username and password
      await handleLogin(trimmedUsername, password);
    } catch (err) {
      const respData = err.response?.data;
      let errMsg = 'Registration failed. Please check your details.';
      if (respData) {
        if (typeof respData === 'string') {
          errMsg = respData;
        } else if (respData.username) {
          errMsg = `Username: ${Array.isArray(respData.username) ? respData.username.join(' ') : respData.username}`;
        } else if (respData.email) {
          errMsg = `Email: ${Array.isArray(respData.email) ? respData.email.join(' ') : respData.email}`;
        } else if (respData.password) {
          errMsg = `Password: ${Array.isArray(respData.password) ? respData.password.join(' ') : respData.password}`;
        } else if (respData.error) {
          errMsg = respData.error;
        } else if (respData.detail) {
          errMsg = respData.detail;
        }
      }
      setError(errMsg);
      setLoading(false);
    }
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 480, maxHeight: '92vh', overflowY: 'auto' }}>
        {/* Header */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
          <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8, margin: 0 }}>
            <Lock size={18} color="var(--accent-primary)" />
            {isRegister ? 'Create New User Account' : 'Sign In to Sports Complex Portal'}
          </h3>
          <button onClick={onClose}><X size={20} /></button>
        </div>

        {error && (
          <div style={{
            padding: '10px 14px',
            backgroundColor: 'var(--accent-danger-subtle, #fee2e2)',
            color: 'var(--accent-danger, #b91c1c)',
            borderRadius: 8,
            fontSize: 12.5,
            marginBottom: 14,
            fontWeight: 600,
            border: '1px solid #fca5a5',
          }}>
            {error}
          </div>
        )}

        {!isRegister ? (
          /* SIGN IN FORM */
          <form onSubmit={(e) => { e.preventDefault(); handleLogin(); }} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
            <div>
              <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Username</label>
              <input
                type="text"
                required
                placeholder="Enter your registered username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                style={{ width: '100%', marginTop: 4 }}
              />
            </div>

            <div>
              <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Password</label>
              <input
                type="password"
                required
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                style={{ width: '100%', marginTop: 4 }}
              />
            </div>

            <button type="submit" disabled={loading} className="btn-primary" style={{ justifyContent: 'center', marginTop: 4, padding: '11px' }}>
              {loading ? 'Authenticating...' : 'Sign In'}
            </button>

            <div style={{ textAlign: 'center', marginTop: 12, fontSize: 12.5, color: 'var(--text-secondary)' }}>
              Don't have an account?{' '}
              <button
                type="button"
                onClick={() => { setIsRegister(true); setError(''); }}
                style={{ color: 'var(--accent-primary)', fontWeight: 700, background: 'none', border: 'none', cursor: 'pointer' }}
              >
                Register here
              </button>
            </div>
          </form>
        ) : (
          /* REGISTRATION FORM (WITH PLAYER, COACH, AND ORG SELECTION) */
          <form onSubmit={handleRegister} style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            {/* Account Role Selector: Player / Coach / Organization */}
            <div>
              <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)', marginBottom: 6, display: 'block' }}>
                Select Account Role / Account Type *
              </label>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 8 }}>
                <button
                  type="button"
                  onClick={() => setRole('PLAYER')}
                  style={{
                    padding: '8px 6px',
                    borderRadius: 8,
                    border: role === 'PLAYER' ? '2px solid var(--accent-primary)' : '1px solid var(--border-color)',
                    backgroundColor: role === 'PLAYER' ? 'var(--accent-primary-subtle, rgba(37, 99, 235, 0.1))' : 'var(--bg-card-subtle)',
                    color: role === 'PLAYER' ? 'var(--accent-primary)' : 'var(--text-secondary)',
                    fontWeight: 800,
                    fontSize: 11.5,
                    cursor: 'pointer',
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    gap: 4
                  }}
                >
                  <User size={16} /> Player
                </button>

                <button
                  type="button"
                  onClick={() => setRole('COACH')}
                  style={{
                    padding: '8px 6px',
                    borderRadius: 8,
                    border: role === 'COACH' ? '2px solid #10b981' : '1px solid var(--border-color)',
                    backgroundColor: role === 'COACH' ? 'rgba(16, 185, 129, 0.1)' : 'var(--bg-card-subtle)',
                    color: role === 'COACH' ? '#059669' : 'var(--text-secondary)',
                    fontWeight: 800,
                    fontSize: 11.5,
                    cursor: 'pointer',
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    gap: 4
                  }}
                >
                  <UserCheck size={16} /> Coach
                </button>

                <button
                  type="button"
                  onClick={() => setRole('ORGANIZER')}
                  style={{
                    padding: '8px 6px',
                    borderRadius: 8,
                    border: role === 'ORGANIZER' ? '2px solid #8b5cf6' : '1px solid var(--border-color)',
                    backgroundColor: role === 'ORGANIZER' ? 'rgba(139, 92, 246, 0.1)' : 'var(--bg-card-subtle)',
                    color: role === 'ORGANIZER' ? '#7c3aed' : 'var(--text-secondary)',
                    fontWeight: 800,
                    fontSize: 11.5,
                    cursor: 'pointer',
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    gap: 4
                  }}
                >
                  <Building2 size={16} /> Organization
                </button>
              </div>
            </div>

            {/* Coach Specific Field: Specialization */}
            {role === 'COACH' && (
              <div style={{
                padding: '10px 12px',
                borderRadius: 8,
                backgroundColor: 'rgba(16, 185, 129, 0.06)',
                border: '1px solid rgba(16, 185, 129, 0.25)',
              }}>
                <label style={{ fontSize: 11.5, fontWeight: 700, color: '#065f46', marginBottom: 4, display: 'block' }}>
                  Coach Specialization & Sport *
                </label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Cricket Strategy & Fast Bowling / Football Tactical"
                  value={specialization}
                  onChange={(e) => setSpecialization(e.target.value)}
                  style={{ width: '100%' }}
                />
              </div>
            )}

            {/* Organization Specific Fields */}
            {role === 'ORGANIZER' && (
              <div style={{
                padding: '10px 12px',
                borderRadius: 8,
                backgroundColor: 'rgba(139, 92, 246, 0.06)',
                border: '1px solid rgba(139, 92, 246, 0.25)',
                display: 'flex',
                flexDirection: 'column',
                gap: 8
              }}>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 700, color: '#5b21b6', marginBottom: 2, display: 'block' }}>
                    Organization / Board Name *
                  </label>
                  <input
                    type="text"
                    required
                    placeholder="e.g. Gujarat State Athletics Council / Titans Club"
                    value={organizationName}
                    onChange={(e) => setOrganizationName(e.target.value)}
                    style={{ width: '100%' }}
                  />
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
                  <div>
                    <label style={{ fontSize: 11, fontWeight: 700, color: '#5b21b6', marginBottom: 2, display: 'block' }}>
                      Primary Sport
                    </label>
                    <select
                      value={sportId}
                      onChange={(e) => setSportId(e.target.value)}
                      style={{ width: '100%', height: 34, fontSize: 12 }}
                    >
                      <option value="">-- Choose Sport --</option>
                      {sportsList.map(s => (
                        <option key={s.id} value={s.id}>{s.name}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label style={{ fontSize: 11, fontWeight: 700, color: '#5b21b6', marginBottom: 2, display: 'block' }}>
                      Initial Team Name (Optional)
                    </label>
                    <input
                      type="text"
                      placeholder="e.g. Titans Squad"
                      value={teamName}
                      onChange={(e) => setTeamName(e.target.value)}
                      style={{ width: '100%', height: 34, fontSize: 12 }}
                    />
                  </div>
                </div>
              </div>
            )}

            {/* Name Fields */}
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
              <div>
                <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>First Name *</label>
                <input
                  type="text"
                  required
                  placeholder="First name"
                  value={firstName}
                  onChange={(e) => setFirstName(e.target.value)}
                  style={{ width: '100%' }}
                />
              </div>
              <div>
                <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Last Name</label>
                <input
                  type="text"
                  placeholder="Last name"
                  value={lastName}
                  onChange={(e) => setLastName(e.target.value)}
                  style={{ width: '100%' }}
                />
              </div>
            </div>

            <div>
              <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Username *</label>
              <input
                type="text"
                required
                placeholder="Choose a username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                style={{ width: '100%' }}
              />
              <span style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 2, display: 'block' }}>
                You will use this exact username to log in
              </span>
            </div>

            <div>
              <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Email *</label>
              <input
                type="email"
                required
                placeholder="user@example.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                style={{ width: '100%' }}
              />
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
              <div>
                <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Password *</label>
                <input
                  type="password"
                  required
                  placeholder="Choose password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  style={{ width: '100%' }}
                />
              </div>
              <div>
                <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Phone</label>
                <input
                  type="text"
                  placeholder="+91..."
                  value={phone}
                  onChange={(e) => setPhone(e.target.value)}
                  style={{ width: '100%' }}
                />
              </div>
            </div>

            <button type="submit" disabled={loading} className="btn-primary" style={{ justifyContent: 'center', marginTop: 6, padding: '11px', fontWeight: 800 }}>
              {loading ? 'Creating Account & Signing In...' : `Register & Sign In as ${role.title ? role.title() : role}`}
            </button>

            <div style={{ textAlign: 'center', marginTop: 4, fontSize: 12.5, color: 'var(--text-secondary)' }}>
              Already have an account?{' '}
              <button
                type="button"
                onClick={() => { setIsRegister(false); setError(''); }}
                style={{ color: 'var(--accent-primary)', fontWeight: 700, background: 'none', border: 'none', cursor: 'pointer' }}
              >
                Sign In
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
}
