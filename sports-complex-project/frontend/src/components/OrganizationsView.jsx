import React, { useState, useEffect, useMemo } from 'react';
import { sportsAPI } from '../api';
import {
  Shield, Plus, Trash2, Building2, User, Phone, Mail, MapPin,
  Trophy, CheckCircle2, AlertCircle, Sparkles, X, Check, Award,
  Star, ChevronDown
} from 'lucide-react';
import { handleImageFallback } from '../imageHelper';

export default function OrganizationsView({
  organizations: propOrgs = [],
  sports: propSports = [],
  coaches: propCoaches = [],
  teams: propTeams = [],
  user,
  onRefresh
}) {
  const [organizations, setOrganizations] = useState(propOrgs);
  const [sports, setSports] = useState(propSports);
  const [coaches, setCoaches] = useState(propCoaches);
  const [teams, setTeams] = useState(propTeams);
  const [loading, setLoading] = useState(false);
  const [showAddModal, setShowAddModal] = useState(false);
  const [saving, setSaving] = useState(false);
  const [successMsg, setSuccessMsg] = useState('');
  const [errorMsg, setErrorMsg] = useState('');

  const [form, setForm] = useState({
    name: '',
    coordinator_name: '',
    coordinator_username: '',
    password: '',
    email: '',
    phone: '',
    city: 'Ahmedabad',
    sport: '',
    initial_team_name: '',
    selected_coach: '',
    active_tournaments_count: 2,
  });

  const isAdmin = user?.role === 'ADMIN';

  const loadData = async () => {
    try {
      setLoading(true);
      const [orgsRes, sportsRes, coachHistRes, teamsRes] = await Promise.allSettled([
        sportsAPI.getOrganizations(),
        sportsAPI.getSports(),
        sportsAPI.getCoachHistory(),
        sportsAPI.getTeams(),
      ]);

      if (orgsRes.status === 'fulfilled') setOrganizations(orgsRes.value.data);
      if (sportsRes.status === 'fulfilled') setSports(sportsRes.value.data);
      if (coachHistRes.status === 'fulfilled') setCoaches(coachHistRes.value.data);
      if (teamsRes.status === 'fulfilled') setTeams(teamsRes.value.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (propOrgs.length > 0) setOrganizations(propOrgs);
    if (propSports.length > 0) setSports(propSports);
    if (propCoaches.length > 0) setCoaches(propCoaches);
    if (propTeams.length > 0) setTeams(propTeams);
  }, [propOrgs, propSports, propCoaches, propTeams]);

  // If initial lists are empty, fetch from API
  useEffect(() => {
    if (propOrgs.length === 0 || propSports.length === 0) {
      loadData();
    }
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    if (!form.name.trim()) {
      setErrorMsg('Organization name is required.');
      return;
    }
    if (!form.sport) {
      setErrorMsg('Please select a primary Sport / Game for this organization.');
      return;
    }
    if (!form.initial_team_name.trim()) {
      setErrorMsg('Please enter an initial Team Name for this organization.');
      return;
    }

    setSaving(true);
    setErrorMsg('');
    try {
      const generatedUsername = form.coordinator_username.trim() || `org_${form.name.toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 10)}`;
      await sportsAPI.createOrganization({
        name: form.name.trim(),
        coordinator_name: form.coordinator_name || 'Sports Secretary',
        coordinator_username: generatedUsername,
        password: form.password || 'org123',
        email: form.email,
        phone: form.phone,
        city: form.city,
        sport: form.sport ? parseInt(form.sport) : null,
        initial_team_name: form.initial_team_name.trim(),
        selected_coach: form.selected_coach ? parseInt(form.selected_coach) : null,
        active_tournaments_count: parseInt(form.active_tournaments_count) || 2,
      });

      setShowAddModal(false);
      setForm({
        name: '',
        coordinator_name: '',
        coordinator_username: '',
        password: '',
        email: '',
        phone: '',
        city: 'Ahmedabad',
        sport: '',
        initial_team_name: '',
        selected_coach: '',
        active_tournaments_count: 2,
      });

      setSuccessMsg(`Organization "${form.name.trim()}" registered successfully with Initial Team "${form.initial_team_name.trim()}"! Sign-in username: "${generatedUsername}".`);
      setTimeout(() => setSuccessMsg(''), 6000);
      await loadData();
      if (onRefresh) onRefresh();
    } catch (err) {
      setErrorMsg(err.response?.data?.name?.[0] || err.response?.data?.error || 'Failed to create organization. Name may already exist.');
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async (id, name) => {
    if (!window.confirm(`Are you sure you want to remove organization "${name}"?`)) return;
    try {
      await sportsAPI.deleteOrganization(id);
      setSuccessMsg(`Organization "${name}" removed successfully.`);
      setTimeout(() => setSuccessMsg(''), 4000);
      await loadData();
      if (onRefresh) onRefresh();
    } catch (e) {
      console.error(e);
      setErrorMsg('Failed to remove organization.');
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 1200, margin: '0 auto', paddingBottom: 40 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Building2 color="var(--accent-primary)" size={28} /> Organization & Event Board Directory
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13, margin: '4px 0 0 0' }}>
            {isAdmin
              ? 'Administrator Privileges: Register new sports organizations with assigned sport, initial team, credentials, and head coach.'
              : 'Registered university sports federations, collegiate councils, and regional tournament boards.'}
          </p>
        </div>

        {isAdmin && (
          <button onClick={() => setShowAddModal(true)} className="btn-primary" style={{ gap: 8 }}>
            <Plus size={16} /> Register New Organization
          </button>
        )}
      </div>

      {/* Notifications */}
      {successMsg && (
        <div style={{ padding: '12px 16px', borderRadius: 12, backgroundColor: '#ecfdf5', color: '#065f46', border: '1px solid #a7f3d0', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}>
          <CheckCircle2 size={16} color="#059669" /> {successMsg}
        </div>
      )}
      {errorMsg && (
        <div style={{ padding: '12px 16px', borderRadius: 12, backgroundColor: '#fef2f2', color: '#b91c1c', border: '1px solid #fecaca', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}>
          <AlertCircle size={16} color="#dc2626" /> {errorMsg}
        </div>
      )}

      {/* Organizations Grid */}
      <div className="grid-cards-orgs" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 340px), 1fr))', gap: 20 }}>
        {organizations.map((org) => {
          // Find teams belonging to this organization
          const orgTeams = teams.filter(t => t.organization === org.id || (t.organization_name && t.organization_name === org.name));
          
          return (
            <div key={org.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                {/* Org Card Header */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 14 }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                    <div style={{ width: 48, height: 48, borderRadius: 12, backgroundColor: '#eff6ff', display: 'flex', alignItems: 'center', justifyContent: 'center', border: '1.5px solid #bfdbfe' }}>
                      <Building2 size={24} color="#2563eb" />
                    </div>
                    <div>
                      <h3 style={{ fontSize: 17, fontWeight: 800, margin: 0, color: 'var(--text-primary)' }}>{org.name}</h3>
                      <div style={{ fontSize: 12, color: 'var(--text-muted)', display: 'flex', alignItems: 'center', gap: 6, marginTop: 3 }}>
                        <MapPin size={12} /> {org.city}
                        {org.sport_name && (
                          <span className="badge badge-upcoming" style={{ fontSize: 10, padding: '2px 8px' }}>
                            {org.sport_name}
                          </span>
                        )}
                      </div>
                    </div>
                  </div>

                  {isAdmin && (
                    <button
                      onClick={() => handleDelete(org.id, org.name)}
                      style={{
                        padding: '6px 8px',
                        borderRadius: 8,
                        backgroundColor: 'var(--bg-card-subtle)',
                        border: '1px solid #fecaca',
                        color: '#dc2626',
                        cursor: 'pointer',
                      }}
                      title="Remove Organization (Admin Only)"
                    >
                      <Trash2 size={15} />
                    </button>
                  )}
                </div>

                {/* Info Box */}
                <div style={{
                  display: 'flex',
                  flexDirection: 'column',
                  gap: 8,
                  fontSize: 12.5,
                  padding: '12px 14px',
                  borderRadius: 12,
                  backgroundColor: 'var(--bg-card-subtle)',
                  border: '1px solid var(--border-color)',
                  marginBottom: 14
                }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Coordinator:</span>
                    <strong>
                      {org.coordinator_name || 'Sports Secretary'}
                      {org.coordinator_username && (
                        <span style={{ fontSize: 11, color: 'var(--accent-primary)', marginLeft: 4 }}>
                          (@{org.coordinator_username})
                        </span>
                      )}
                    </strong>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Contact Email:</span>
                    <span style={{ color: 'var(--accent-primary)', fontWeight: 600 }}>{org.email || 'events@sportsguild.org'}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Appointed Coach:</span>
                    <span style={{ color: org.selected_coach_name ? '#059669' : '#d97706', fontWeight: 700 }}>
                      {org.selected_coach_name ? `📋 ${org.selected_coach_name}` : '⚠️ Unassigned'}
                    </span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Tournaments Hosted:</span>
                    <strong>🏆 {org.active_tournaments_count || 2} Active</strong>
                  </div>
                </div>

                {/* Managed Teams Section */}
                <div style={{ marginBottom: 12 }}>
                  <div style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', marginBottom: 6, display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Shield size={13} color="var(--accent-primary)" />
                    Associated Teams ({orgTeams.length}):
                  </div>
                  {orgTeams.length > 0 ? (
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                      {orgTeams.map(t => (
                        <span
                          key={t.id}
                          style={{
                            fontSize: 11.5,
                            fontWeight: 700,
                            padding: '4px 10px',
                            borderRadius: 8,
                            backgroundColor: 'var(--bg-card)',
                            border: '1px solid var(--border-color)',
                            color: 'var(--text-primary)',
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: 4
                          }}
                        >
                          🛡 {t.name}
                        </span>
                      ))}
                    </div>
                  ) : (
                    <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontStyle: 'italic' }}>
                      No separate team chartered yet
                    </div>
                  )}
                </div>
              </div>

              <div style={{ fontSize: 11, color: '#059669', fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6, paddingTop: 10, borderTop: '1px solid var(--border-color)' }}>
                <CheckCircle2 size={13} color="#10b981" /> Authorized to charter teams, hire coaches & book facilities
              </div>
            </div>
          );
        })}
      </div>

      {/* Register Organization Modal */}
      {showAddModal && (
        <div className="modal-overlay" onClick={() => setShowAddModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 540, maxHeight: '90vh', overflowY: 'auto' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18, borderBottom: '1px solid var(--border-color)', paddingBottom: 12 }}>
              <div>
                <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8, margin: 0 }}>
                  <Building2 size={20} color="var(--accent-primary)" /> Register New Sports Organization
                </h3>
                <span style={{ fontSize: 11.5, color: 'var(--text-secondary)' }}>
                  Define organization name, primary game/sport, initial squad team, credentials & head coach
                </span>
              </div>
              <button onClick={() => setShowAddModal(false)}><X size={20} /></button>
            </div>

            <form onSubmit={handleCreate} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              {/* Organization Name */}
              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>
                  Organization / Athletic Board Name *
                </label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Gujarat State Athletics Board / Titans Sports Club"
                  value={form.name}
                  onChange={(e) => setForm({ ...form, name: e.target.value })}
                  style={{ width: '100%', marginTop: 4 }}
                />
              </div>

              {/* Sport Selection (Required) & Initial Team Name (Required) */}
              <div style={{
                padding: '14px',
                borderRadius: 12,
                backgroundColor: 'rgba(37, 99, 235, 0.05)',
                border: '1.5px solid rgba(37, 99, 235, 0.25)',
                display: 'flex',
                flexDirection: 'column',
                gap: 12
              }}>
                <div style={{ fontSize: 12, fontWeight: 800, color: 'var(--accent-primary)', display: 'flex', alignItems: 'center', gap: 6 }}>
                  <Sparkles size={14} /> Sport Category & Initial Team Definition
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                  <div>
                    <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-muted)' }}>
                      Sport / Game *
                    </label>
                    <select
                      required
                      value={form.sport}
                      onChange={(e) => setForm({ ...form, sport: e.target.value })}
                      style={{ width: '100%', marginTop: 4, fontWeight: 700 }}
                    >
                      <option value="">-- Choose Sport --</option>
                      {sports.map((s) => (
                        <option key={s.id} value={s.id}>
                          {s.name} ({s.category || 'Athletics'})
                        </option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-muted)' }}>
                      Initial Team Name *
                    </label>
                    <input
                      type="text"
                      required
                      placeholder="e.g. Vikram Titans / Falcons"
                      value={form.initial_team_name}
                      onChange={(e) => setForm({ ...form, initial_team_name: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    />
                  </div>
                </div>
              </div>

              {/* Rich Coach Selection */}
              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)', marginBottom: 4, display: 'block' }}>
                  Assign Head Coach (Upgraded Selection)
                </label>
                <select
                  value={form.selected_coach}
                  onChange={(e) => setForm({ ...form, selected_coach: e.target.value })}
                  style={{ width: '100%', padding: '9px 12px', borderRadius: 8, fontSize: 12.5 }}
                >
                  <option value="">-- Choose Coach (Optional at Registration) --</option>
                  {coaches.map((c) => {
                    const cId = c.coach || c.coach_user_id || c.id;
                    return (
                      <option key={cId} value={cId}>
                        📋 {c.coach_name} — {c.specialization || 'Tactical'} | {c.experience_years ?? 5}y Exp | {c.win_percentage ?? 80}% Win Rate
                      </option>
                    );
                  })}
                </select>
                <span style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 4, display: 'block' }}>
                  Coaches can also be appointed or re-assigned at any time from the Manage Coaches portal.
                </span>
              </div>

              {/* Coordinator Details */}
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Chief Coordinator Name</label>
                  <input
                    type="text"
                    placeholder="e.g. Dr. K. P. Sharma"
                    value={form.coordinator_name}
                    onChange={(e) => setForm({ ...form, coordinator_name: e.target.value })}
                    style={{ width: '100%', marginTop: 2 }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>City / Region</label>
                  <input
                    type="text"
                    placeholder="e.g. Ahmedabad"
                    value={form.city}
                    onChange={(e) => setForm({ ...form, city: e.target.value })}
                    style={{ width: '100%', marginTop: 2 }}
                  />
                </div>
              </div>

              {/* Contact Information */}
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Official Email</label>
                  <input
                    type="email"
                    placeholder="sports@university.edu"
                    value={form.email}
                    onChange={(e) => setForm({ ...form, email: e.target.value })}
                    style={{ width: '100%', marginTop: 2 }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 600, color: 'var(--text-muted)' }}>Contact Phone</label>
                  <input
                    type="text"
                    placeholder="+91..."
                    value={form.phone}
                    onChange={(e) => setForm({ ...form, phone: e.target.value })}
                    style={{ width: '100%', marginTop: 2 }}
                  />
                </div>
              </div>

              {/* Login Credentials */}
              <div style={{
                padding: '12px 14px',
                borderRadius: 10,
                backgroundColor: 'var(--bg-card-subtle)',
                border: '1px solid var(--border-color)',
                display: 'grid',
                gridTemplateColumns: '1fr 1fr',
                gap: 12
              }}>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-primary)' }}>Sign-In Username *</label>
                  <input
                    type="text"
                    placeholder="e.g. org_titans"
                    value={form.coordinator_username}
                    onChange={(e) => setForm({ ...form, coordinator_username: e.target.value })}
                    style={{ width: '100%', marginTop: 2 }}
                  />
                  <span style={{ fontSize: 10.5, color: 'var(--text-muted)' }}>Used by Organization to sign in</span>
                </div>
                <div>
                  <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-primary)' }}>Sign-In Password</label>
                  <input
                    type="password"
                    placeholder="Default: org123"
                    value={form.password}
                    onChange={(e) => setForm({ ...form, password: e.target.value })}
                    style={{ width: '100%', marginTop: 2 }}
                  />
                  <span style={{ fontSize: 10.5, color: 'var(--text-muted)' }}>Leave blank for <code>org123</code></span>
                </div>
              </div>

              <button
                type="submit"
                disabled={saving}
                className="btn-primary"
                style={{ justifyContent: 'center', marginTop: 8, padding: '11px', fontWeight: 800 }}
              >
                {saving ? 'Creating Organization & Initial Team...' : 'Register Organization & Team'}
              </button>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
