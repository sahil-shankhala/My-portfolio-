import React, { useState } from 'react';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  Trophy, Calendar, MapPin, Award, Plus, X, Users, Check
} from 'lucide-react';

export default function TournamentsView({ tournaments, sports, user, onRefresh }) {
  const [filter, setFilter] = useState('ALL');
  const [showModal, setShowModal] = useState(false);
  const [form, setForm] = useState({
    title: '',
    sport: sports[0]?.id || 1,
    start_date: '',
    end_date: '',
    venue: '',
    prize_pool: '₹50,000 + Medals',
    status: 'UPCOMING',
    description: '',
    banner_url: 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?w=800',
  });
  const [saving, setSaving] = useState(false);

  const canCreate = user && ['ADMIN', 'ORGANIZER'].includes(user.role);

  const filteredTournaments = tournaments.filter((t) => {
    if (filter === 'ALL') return true;
    return t.status === filter;
  });

  const handleCreate = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      await sportsAPI.createTournament(form);
      setShowModal(false);
      onRefresh();
    } catch (err) {
      console.error(err);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Trophy color="var(--accent-warning)" size={26} /> Tournaments & Championships
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13 }}>
            Inter-college, university leagues, knockouts, and prize tournaments
          </p>
        </div>

        <div style={{ display: 'flex', gap: 12 }}>
          {/* Status Tabs */}
          <div style={{ display: 'flex', backgroundColor: 'var(--bg-card-subtle)', borderRadius: 10, padding: 4 }}>
            {['ALL', 'ONGOING', 'UPCOMING', 'COMPLETED'].map((st) => (
              <button
                key={st}
                onClick={() => setFilter(st)}
                style={{
                  padding: '6px 12px',
                  borderRadius: 8,
                  fontSize: 12,
                  fontWeight: 700,
                  backgroundColor: filter === st ? 'var(--bg-card)' : 'transparent',
                  color: filter === st ? 'var(--accent-primary)' : 'var(--text-muted)',
                  boxShadow: filter === st ? 'var(--shadow-sm)' : 'none',
                }}
              >
                {st}
              </button>
            ))}
          </div>

          {canCreate && (
            <button onClick={() => setShowModal(true)} className="btn-primary">
              <Plus size={16} /> New Tournament
            </button>
          )}
        </div>
      </div>

      {/* Tournaments Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 340px), 1fr))', gap: 20 }}>
        {filteredTournaments.map((t) => (
          <div key={t.id} className="card" style={{ padding: 0, overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
            <div style={{ position: 'relative', height: 160 }}>
              <img
                src={t.banner_url || 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=800&q=80'}
                alt={t.title}
                onError={(e) => handleImageFallback(e, 'facility', t.title?.substring(0, 2).toUpperCase())}
                style={{ width: '100%', height: '100%', objectFit: 'cover' }}
              />
              <div style={{
                position: 'absolute',
                top: 12,
                right: 12,
              }}>
                <span className={`badge ${t.status === 'ONGOING' ? 'badge-live' : t.status === 'COMPLETED' ? 'badge-completed' : 'badge-upcoming'}`}>
                  {t.status}
                </span>
              </div>
              <div style={{
                position: 'absolute',
                bottom: 12,
                left: 12,
                backgroundColor: 'rgba(0,0,0,0.65)',
                color: '#ffffff',
                padding: '4px 10px',
                borderRadius: 6,
                fontSize: 11,
                fontWeight: 700,
                backdropFilter: 'blur(4px)'
              }}>
                {t.sport_name}
              </div>
            </div>

            <div style={{ padding: 20, flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                <h3 style={{ fontSize: 17, fontWeight: 800, marginBottom: 8 }}>{t.title}</h3>
                <p style={{ fontSize: 13, color: 'var(--text-secondary)', marginBottom: 14, lineHeight: 1.5 }}>
                  {t.description || 'Official college sports league authorized under university athletics board.'}
                </p>

                <div style={{ display: 'flex', flexDirection: 'column', gap: 6, fontSize: 12.5, color: 'var(--text-muted)' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Calendar size={14} color="var(--accent-primary)" />
                    <span>{t.start_date} to {t.end_date}</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                    <MapPin size={14} color="#ef4444" />
                    <span>{t.venue}</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6, color: 'var(--accent-warning)', fontWeight: 700 }}>
                    <Award size={14} />
                    <span>Prize Pool: {t.prize_pool}</span>
                  </div>
                </div>
              </div>

              {t.teams_details && t.teams_details.length > 0 && (
                <div style={{ marginTop: 16, paddingTop: 12, borderTop: '1px solid var(--border-color)', display: 'flex', alignItems: 'center', gap: 8 }}>
                  <Users size={14} color="var(--text-muted)" />
                  <span style={{ fontSize: 12, fontWeight: 600 }}>Participating:</span>
                  <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                    {t.teams_details.map((team) => (
                      <span key={team.id} style={{ fontSize: 11, padding: '2px 8px', borderRadius: 4, background: 'var(--bg-card-subtle)', fontWeight: 700 }}>
                        {team.name}
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>

      {/* Create Tournament Modal */}
      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800 }}>Create New Tournament</h3>
              <button onClick={() => setShowModal(false)}><X size={20} /></button>
            </div>

            <form onSubmit={handleCreate} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Tournament Title</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Annual GTU Football Championship 2026"
                  value={form.title}
                  onChange={(e) => setForm({ ...form, title: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Sport</label>
                  <select
                    value={form.sport}
                    onChange={(e) => setForm({ ...form, sport: e.target.value })}
                    style={{ width: '100%' }}
                  >
                    {sports.map((s) => (
                      <option key={s.id} value={s.id}>{s.name}</option>
                    ))}
                  </select>
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Status</label>
                  <select
                    value={form.status}
                    onChange={(e) => setForm({ ...form, status: e.target.value })}
                    style={{ width: '100%' }}
                  >
                    <option value="UPCOMING">Upcoming</option>
                    <option value="ONGOING">Ongoing</option>
                    <option value="COMPLETED">Completed</option>
                  </select>
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Start Date</label>
                  <input
                    type="date"
                    required
                    value={form.start_date}
                    onChange={(e) => setForm({ ...form, start_date: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>End Date</label>
                  <input
                    type="date"
                    required
                    value={form.end_date}
                    onChange={(e) => setForm({ ...form, end_date: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Venue / Ground</label>
                  <input
                    type="text"
                    required
                    placeholder="e.g. Main Cricket Oval & Turf 1"
                    value={form.venue}
                    onChange={(e) => setForm({ ...form, venue: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Prize Pool</label>
                  <input
                    type="text"
                    value={form.prize_pool}
                    onChange={(e) => setForm({ ...form, prize_pool: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Description / Rules</label>
                <textarea
                  rows={3}
                  value={form.description}
                  onChange={(e) => setForm({ ...form, description: e.target.value })}
                  style={{ width: '100%' }}
                  placeholder="Details, eligibility criteria, match timings..."
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                <button type="button" onClick={() => setShowModal(false)} className="btn-secondary">Cancel</button>
                <button type="submit" disabled={saving} className="btn-primary">
                  <Check size={16} /> {saving ? 'Creating...' : 'Create Tournament'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

