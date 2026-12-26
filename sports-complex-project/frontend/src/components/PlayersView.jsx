import React, { useState } from 'react';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  Users, Search, Filter, Trophy, Activity, Heart,
  Shield, Edit3, Check, Star, Phone, Award, X
} from 'lucide-react';

export default function PlayersView({ players, sports, user, onRefresh }) {
  const [selectedSport, setSelectedSport] = useState('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [activePlayer, setActivePlayer] = useState(null);
  const [editMode, setEditMode] = useState(false);
  const [editForm, setEditForm] = useState({});
  const [saving, setSaving] = useState(false);

  const canEdit = user && ['ADMIN', 'COACH'].includes(user.role);

  const getPrimaryLabel = (sport) => {
    const s = (sport || '').toLowerCase();
    if (s.includes('cricket')) return 'RUNS';
    if (s.includes('football')) return 'GOALS';
    if (s.includes('badminton')) return 'WINS';
    if (s.includes('basketball')) return 'POINTS';
    return 'SCORE';
  };

  const getSecondaryLabel = (sport) => {
    const s = (sport || '').toLowerCase();
    if (s.includes('cricket')) return 'WICKETS';
    if (s.includes('football')) return 'ASSISTS';
    if (s.includes('badminton')) return 'TITLES';
    if (s.includes('basketball')) return 'REBOUNDS';
    return 'POINTS';
  };

  const filteredPlayers = players.filter((p) => {
    const matchesSport = selectedSport === 'ALL' || p.sport_name === selectedSport;
    const name = `${p.user_info?.first_name || ''} ${p.user_info?.last_name || ''} ${p.user_info?.username || ''}`.toLowerCase();
    const pos = (p.position || '').toLowerCase();
    const matchesSearch = name.includes(searchQuery.toLowerCase()) || pos.includes(searchQuery.toLowerCase());
    return matchesSport && matchesSearch;
  });

  const handleOpenDetail = (player) => {
    setActivePlayer(player);
    setEditMode(false);
    setEditForm({
      matches_played: player.matches_played,
      runs_or_goals: player.runs_or_goals,
      wickets_or_assists: player.wickets_or_assists,
      fitness_score: player.fitness_score,
      mvp_awards: player.mvp_awards,
      win_rate: player.win_rate,
    });
  };

  const handleSaveStats = async (e) => {
    e.preventDefault();
    if (!activePlayer) return;
    setSaving(true);
    try {
      await sportsAPI.updatePlayerStats(activePlayer.id, editForm);
      onRefresh();
      setEditMode(false);
      setActivePlayer({ ...activePlayer, ...editForm });
    } catch (err) {
      console.error('Failed to update stats', err);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Header & Controls */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Users color="var(--accent-primary)" size={26} /> Player Directory & Performance Analytics
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13 }}>
            Official athlete profiles, physical metrics, fitness tracker, and match stats
          </p>
        </div>

        {/* Search & Sport Filter */}
        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <div style={{ position: 'relative' }}>
            <Search size={16} style={{ position: 'absolute', left: 12, top: 12, color: 'var(--text-muted)' }} />
            <input
              type="text"
              placeholder="Search athlete or role..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              style={{ paddingLeft: 36, minWidth: 220 }}
            />
          </div>

          <select value={selectedSport} onChange={(e) => setSelectedSport(e.target.value)} style={{ minWidth: 140 }}>
            <option value="ALL">All Sports</option>
            {sports.map((s) => (
              <option key={s.id} value={s.name}>{s.name}</option>
            ))}
          </select>
        </div>
      </div>

      {/* Players Cards Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 300px), 1fr))', gap: 20 }}>
        {filteredPlayers.map((player) => {
          const u = player.user_info || {};
          const fullName = u.full_name || u.username || 'Student Athlete';
          const avatar = u.profile?.avatar_url || 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150';

          return (
            <div key={player.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                {/* Header with Jersey Badge */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 14 }}>
                  <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
                    <img
                      src={avatar}
                      alt={fullName}
                      onError={(e) => handleImageFallback(e, 'athlete', fullName.substring(0, 2).toUpperCase())}
                      style={{ width: 52, height: 52, borderRadius: '50%', objectFit: 'cover', border: '2px solid var(--accent-primary)' }}
                    />
                    <div>
                      <h3 style={{ fontSize: 16, fontWeight: 800 }}>{fullName}</h3>
                      <div style={{ fontSize: 12, color: 'var(--accent-primary)', fontWeight: 600 }}>
                        {player.position}
                      </div>
                    </div>
                  </div>

                  <div style={{
                    width: 38,
                    height: 38,
                    borderRadius: 10,
                    backgroundColor: 'var(--accent-primary-subtle)',
                    color: 'var(--accent-primary)',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontWeight: 900,
                    fontSize: 14,
                    fontFamily: 'var(--font-mono)'
                  }}>
                    #{player.jersey_number}
                  </div>
                </div>

                {/* Team & Sport Info */}
                <div style={{ display: 'flex', gap: 8, marginBottom: 14, flexWrap: 'wrap' }}>
                  <span className="badge badge-upcoming" style={{ fontSize: 11 }}>
                    ⚽ {player.sport_name || 'Multi-Sport'}
                  </span>
                  {player.team_name && (
                    <span className="badge badge-completed" style={{ fontSize: 11 }}>
                      🛡️ {player.team_name}
                    </span>
                  )}
                </div>

                {/* Performance Stats Mini Grid */}
                <div style={{
                  display: 'grid',
                  gridTemplateColumns: 'repeat(3, 1fr)',
                  gap: 8,
                  padding: '10px 12px',
                  backgroundColor: 'var(--bg-card-subtle)',
                  borderRadius: 12,
                  textAlign: 'center',
                  marginBottom: 14
                }}>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>MATCHES</div>
                    <div style={{ fontSize: 16, fontWeight: 800, fontFamily: 'var(--font-mono)' }}>{player.matches_played}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>{getPrimaryLabel(player.sport_name)}</div>
                    <div style={{ fontSize: 16, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-primary)' }}>{player.runs_or_goals}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>{getSecondaryLabel(player.sport_name)}</div>
                    <div style={{ fontSize: 16, fontWeight: 800, fontFamily: 'var(--font-mono)' }}>{player.wickets_or_assists}</div>
                  </div>
                </div>

                {/* Fitness Bar */}
                <div style={{ marginBottom: 16 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, fontWeight: 700, marginBottom: 4 }}>
                    <span style={{ display: 'flex', alignItems: 'center', gap: 4, color: 'var(--accent-success)' }}>
                      <Activity size={14} /> Fitness Index
                    </span>
                    <span style={{ fontFamily: 'var(--font-mono)' }}>{player.fitness_score}%</span>
                  </div>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div
                      style={{
                        width: `${Math.min(100, player.fitness_score)}%`,
                        height: '100%',
                        background: player.fitness_score > 85 ? 'linear-gradient(90deg, #10b981, #059669)' : 'linear-gradient(90deg, #f59e0b, #d97706)',
                        borderRadius: 3
                      }}
                    />
                  </div>
                </div>
              </div>

              {/* Action Button */}
              <button
                onClick={() => handleOpenDetail(player)}
                className="btn-secondary"
                style={{ width: '100%', justifyContent: 'center' }}
              >
                View Full Player Data
              </button>
            </div>
          );
        })}
      </div>

      {/* Player Detailed Profile & Edit Modal */}
      {activePlayer && (
        <div className="modal-overlay" onClick={() => setActivePlayer(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 600 }}>
            {/* Modal Header */}
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Trophy color="var(--accent-warning)" size={20} /> Athlete Performance File
              </h3>
              <button onClick={() => setActivePlayer(null)} style={{ color: 'var(--text-muted)' }}>
                <X size={20} />
              </button>
            </div>

            {/* Athlete Header */}
            <div style={{ display: 'flex', gap: 16, alignItems: 'center', marginBottom: 20, paddingBottom: 16, borderBottom: '1px solid var(--border-color)' }}>
              <img
                src={activePlayer.user_info?.profile?.avatar_url || 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150'}
                alt=""
                onError={(e) => handleImageFallback(e, 'athlete', (activePlayer.user_info?.full_name || 'SC').substring(0, 2).toUpperCase())}
                style={{ width: 72, height: 72, borderRadius: '50%', objectFit: 'cover', border: '3px solid var(--accent-primary)' }}
              />
              <div style={{ flex: 1 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                  <h2 style={{ fontSize: 20, fontWeight: 800 }}>{activePlayer.user_info?.full_name}</h2>
                  <span className="badge badge-upcoming">Jersey #{activePlayer.jersey_number}</span>
                </div>
                <div style={{ color: 'var(--accent-primary)', fontWeight: 600, fontSize: 14 }}>
                  {activePlayer.position} • {activePlayer.sport_name}
                </div>
                <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>
                  Team: {activePlayer.team_name || 'Free Agent / Academy Squad'}
                </div>
              </div>
            </div>

            {/* Physical Profile Metrics */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 10, marginBottom: 20 }}>
              <div style={{ padding: 10, background: 'var(--bg-card-subtle)', borderRadius: 10, textAlign: 'center' }}>
                <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>BLOOD</div>
                <div style={{ fontWeight: 800 }}>{activePlayer.blood_group}</div>
              </div>
              <div style={{ padding: 10, background: 'var(--bg-card-subtle)', borderRadius: 10, textAlign: 'center' }}>
                <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>HEIGHT</div>
                <div style={{ fontWeight: 800 }}>{activePlayer.height_cm} cm</div>
              </div>
              <div style={{ padding: 10, background: 'var(--bg-card-subtle)', borderRadius: 10, textAlign: 'center' }}>
                <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>WEIGHT</div>
                <div style={{ fontWeight: 800 }}>{activePlayer.weight_kg} kg</div>
              </div>
              <div style={{ padding: 10, background: 'var(--bg-card-subtle)', borderRadius: 10, textAlign: 'center' }}>
                <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>WIN RATE</div>
                <div style={{ fontWeight: 800, color: 'var(--accent-success)' }}>{activePlayer.win_rate}%</div>
              </div>
            </div>

            {/* Achievements */}
            <div style={{ marginBottom: 20 }}>
              <h4 style={{ fontSize: 13, fontWeight: 700, color: 'var(--text-secondary)', marginBottom: 6, display: 'flex', alignItems: 'center', gap: 6 }}>
                <Award size={15} color="var(--accent-warning)" /> Career Honors & Accolades
              </h4>
              <p style={{ fontSize: 13, backgroundColor: 'var(--bg-card-subtle)', padding: '10px 14px', borderRadius: 10, color: 'var(--text-primary)' }}>
                {activePlayer.achievements || 'Recognized College Sports Representative'}
              </p>
            </div>

            {/* Stats Editor for Coach & Admin */}
            {canEdit && (
              <div style={{ backgroundColor: 'var(--bg-card-subtle)', padding: 16, borderRadius: 12, border: '1px solid var(--border-color)' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                  <span style={{ fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Edit3 size={15} color="var(--accent-primary)" /> Coach & Admin Stats Editor
                  </span>
                  {!editMode ? (
                    <button onClick={() => setEditMode(true)} className="btn-secondary" style={{ padding: '4px 10px', fontSize: 11 }}>
                      Edit Stats
                    </button>
                  ) : (
                    <button onClick={() => setEditMode(false)} style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                      Cancel
                    </button>
                  )}
                </div>

                {editMode ? (
                  <form onSubmit={handleSaveStats} style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 10 }}>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Matches</label>
                      <input
                        type="number"
                        value={editForm.matches_played}
                        onChange={(e) => setEditForm({ ...editForm, matches_played: parseInt(e.target.value) || 0 })}
                        style={{ width: '100%' }}
                      />
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>{getPrimaryLabel(activePlayer?.sport_name)}</label>
                      <input
                        type="number"
                        value={editForm.runs_or_goals}
                        onChange={(e) => setEditForm({ ...editForm, runs_or_goals: parseInt(e.target.value) || 0 })}
                        style={{ width: '100%' }}
                      />
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>{getSecondaryLabel(activePlayer?.sport_name)}</label>
                      <input
                        type="number"
                        value={editForm.wickets_or_assists}
                        onChange={(e) => setEditForm({ ...editForm, wickets_or_assists: parseInt(e.target.value) || 0 })}
                        style={{ width: '100%' }}
                      />
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Fitness (%)</label>
                      <input
                        type="number"
                        value={editForm.fitness_score}
                        onChange={(e) => setEditForm({ ...editForm, fitness_score: parseInt(e.target.value) || 0 })}
                        style={{ width: '100%' }}
                      />
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>MVP Awards</label>
                      <input
                        type="number"
                        value={editForm.mvp_awards}
                        onChange={(e) => setEditForm({ ...editForm, mvp_awards: parseInt(e.target.value) || 0 })}
                        style={{ width: '100%' }}
                      />
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Win Rate (%)</label>
                      <input
                        type="number"
                        value={editForm.win_rate}
                        onChange={(e) => setEditForm({ ...editForm, win_rate: parseFloat(e.target.value) || 0 })}
                        style={{ width: '100%' }}
                      />
                    </div>

                    <div style={{ gridColumn: 'span 3', display: 'flex', justifyContent: 'flex-end', marginTop: 10 }}>
                      <button type="submit" disabled={saving} className="btn-primary">
                        <Check size={16} /> {saving ? 'Saving...' : 'Save Updated Stats'}
                      </button>
                    </div>
                  </form>
                ) : (
                  <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>
                    Coach can update player records after training drills and tournaments.
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

