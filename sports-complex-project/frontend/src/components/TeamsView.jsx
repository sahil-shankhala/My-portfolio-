import React, { useState } from 'react';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  Shield, Users, Plus, Check, X, Award, Flame, Building2, UserCheck,
  Sparkles, Edit3, Trash2, CheckCircle2, AlertCircle, Trophy, Star,
  UserPlus, UserMinus, Shirt, User
} from 'lucide-react';

export default function TeamsView({
  teams = [],
  sports = [],
  coaches = [],
  organizations = [],
  players: propPlayers = [],
  user,
  onRefresh
}) {
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [showEditModal, setShowEditModal] = useState(false);
  const [editingTeam, setEditingTeam] = useState(null);
  const [modalTab, setModalTab] = useState('details'); // 'details' | 'roster'

  const [form, setForm] = useState({
    name: '',
    sport: sports[0]?.id || 1,
    organization: '',
    coach: '',
    captain: '',
    wins: 0,
    losses: 0,
    draws: 0,
    logo_url: 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80',
  });

  // State for adding a new player to the team
  const [newPlayerId, setNewPlayerId] = useState('');
  const [newPlayerPosition, setNewPlayerPosition] = useState('All-Rounder');
  const [newPlayerJersey, setNewPlayerJersey] = useState(10);
  const [playerActionLoading, setPlayerActionLoading] = useState(false);

  // Expanded squad previews on team cards
  const [expandedTeamSquadId, setExpandedTeamSquadId] = useState(null);

  const [saving, setSaving] = useState(false);
  const [errorMsg, setErrorMsg] = useState('');
  const [successMsg, setSuccessMsg] = useState('');

  // Roles & Permissions
  const isOrg = user && (user.role === 'ORGANIZER' || user.role === 'ORGANIZATION');
  const isAdmin = user && user.role === 'ADMIN';
  const isCoach = user && user.role === 'COACH';
  const canManage = Boolean(!user || ['ADMIN', 'ORGANIZER', 'ORGANIZATION', 'COACH'].includes(user.role));

  // Identify Organization for current logged-in Organizer
  const userOrg = organizations.find(
    o => o.coordinator === user?.id || o.coordinator_username === user?.username
  );

  const presetLogos = [
    { label: '🦁 Royal Lions', url: 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80' },
    { label: '🦅 Falcon Strikers', url: 'https://images.unsplash.com/photo-1574629810360-7efbbe195018?auto=format&fit=crop&w=200&q=80' },
    { label: '⚡ Thunder Wolves', url: 'https://images.unsplash.com/photo-1508098682722-e99c43a406b2?auto=format&fit=crop&w=200&q=80' },
    { label: '🛡 Apex Warriors', url: 'https://images.unsplash.com/photo-1517649763962-0c623266ddc0?auto=format&fit=crop&w=200&q=80' },
    { label: '🔥 Fire Hawks', url: 'https://images.unsplash.com/photo-1461896836934-ffe607ba8211?auto=format&fit=crop&w=200&q=80' },
  ];

  // Common speciality presets for sports
  const specialityPresets = [
    'All-Rounder',
    'Opening Batsman',
    'Middle-Order Batsman',
    'Wicket Keeper',
    'Fast Bowler',
    'Spin Bowler',
    'Finisher',
    'Striker / Center Forward',
    'Winger',
    'Attacking Midfielder',
    'Defensive Midfielder',
    'Center Back / Defender',
    'Goalkeeper',
    'Point Guard',
    'Shooting Guard',
    'Small Forward',
    'Power Forward',
    'Center',
    'Singles Specialist',
    'Doubles Specialist',
    'Smash Specialist',
    'Team Captain',
  ];

  const openCreateModal = () => {
    setErrorMsg('');
    setForm({
      name: '',
      sport: sports[0]?.id || 1,
      organization: userOrg ? userOrg.id : '',
      coach: userOrg?.selected_coach || '',
      captain: '',
      wins: 0,
      losses: 0,
      draws: 0,
      logo_url: 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80',
    });
    setShowCreateModal(true);
  };

  const openEditModal = (team, initialTab = 'details') => {
    setErrorMsg('');
    setEditingTeam(team);
    setModalTab(initialTab);
    setForm({
      name: team.name || '',
      sport: team.sport || (sports.find(s => s.name === team.sport_name)?.id) || sports[0]?.id || 1,
      organization: team.organization || '',
      coach: team.coach || '',
      captain: team.captain || '',
      wins: team.wins ?? 0,
      losses: team.losses ?? 0,
      draws: team.draws ?? 0,
      logo_url: team.logo_url || 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80',
    });
    setNewPlayerId('');
    setNewPlayerPosition('All-Rounder');
    setNewPlayerJersey(10);
    setShowEditModal(true);
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    if (!form.name.trim()) {
      setErrorMsg('Team name is required.');
      return;
    }
    setSaving(true);
    setErrorMsg('');
    try {
      const payload = {
        name: form.name.trim(),
        sport: parseInt(form.sport),
        wins: parseInt(form.wins) || 0,
        losses: parseInt(form.losses) || 0,
        draws: parseInt(form.draws) || 0,
        logo_url: form.logo_url,
      };
      if (form.organization) payload.organization = parseInt(form.organization);
      else if (userOrg) payload.organization = userOrg.id;

      if (form.coach) payload.coach = parseInt(form.coach);
      if (form.captain) payload.captain = parseInt(form.captain);

      await sportsAPI.createTeam(payload);
      setShowCreateModal(false);
      setSuccessMsg(`Team "${form.name.trim()}" registered successfully!`);
      setTimeout(() => setSuccessMsg(''), 4000);
      if (onRefresh) onRefresh();
    } catch (err) {
      console.error('Failed to create team:', err);
      setErrorMsg(err.response?.data?.name?.[0] || err.response?.data?.error || 'Failed to create team.');
    } finally {
      setSaving(false);
    }
  };

  const handleUpdate = async (e) => {
    e.preventDefault();
    if (!editingTeam) return;
    if (!form.name.trim()) {
      setErrorMsg('Team name is required.');
      return;
    }
    setSaving(true);
    setErrorMsg('');
    try {
      const payload = {
        name: form.name.trim(),
        sport: parseInt(form.sport),
        wins: parseInt(form.wins) || 0,
        losses: parseInt(form.losses) || 0,
        draws: parseInt(form.draws) || 0,
        logo_url: form.logo_url,
      };
      if (form.organization !== undefined) {
        payload.organization = form.organization ? parseInt(form.organization) : null;
      }
      if (form.coach !== undefined) {
        payload.coach = form.coach ? parseInt(form.coach) : null;
      }
      if (form.captain !== undefined) {
        payload.captain = form.captain ? parseInt(form.captain) : null;
      }

      await sportsAPI.updateTeam(editingTeam.id, payload);
      setShowEditModal(false);
      setEditingTeam(null);
      setSuccessMsg(`Team "${form.name.trim()}" updated successfully!`);
      setTimeout(() => setSuccessMsg(''), 4000);
      if (onRefresh) onRefresh();
    } catch (err) {
      console.error('Failed to update team:', err);
      setErrorMsg(err.response?.data?.name?.[0] || err.response?.data?.error || 'Failed to update team.');
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async (teamId, teamName) => {
    if (!window.confirm(`Are you sure you want to remove team "${teamName}"?`)) return;
    try {
      await sportsAPI.deleteTeam(teamId);
      setSuccessMsg(`Team "${teamName}" removed successfully.`);
      setTimeout(() => setSuccessMsg(''), 4000);
      if (onRefresh) onRefresh();
    } catch (err) {
      console.error('Failed to delete team:', err);
      setErrorMsg('Failed to remove team. It may be linked to tournament matches.');
    }
  };

  // ROSTER / PLAYER ACTIONS
  const handleUpdatePlayerSpeciality = async (playerId, position, jerseyNumber) => {
    setPlayerActionLoading(true);
    setErrorMsg('');
    try {
      await sportsAPI.updatePlayer(playerId, {
        position: position.trim(),
        jersey_number: parseInt(jerseyNumber) || 10,
      });
      setSuccessMsg('Player speciality & jersey updated successfully!');
      setTimeout(() => setSuccessMsg(''), 3000);
      if (onRefresh) onRefresh();
    } catch (err) {
      console.error('Failed to update player:', err);
      setErrorMsg('Failed to update player speciality.');
    } finally {
      setPlayerActionLoading(false);
    }
  };

  const handleRemovePlayerFromTeam = async (playerId, playerName) => {
    if (!window.confirm(`Remove ${playerName} from ${editingTeam.name}?`)) return;
    setPlayerActionLoading(true);
    setErrorMsg('');
    try {
      await sportsAPI.updatePlayer(playerId, {
        team: null,
      });
      setSuccessMsg(`${playerName} has been removed from ${editingTeam.name}.`);
      setTimeout(() => setSuccessMsg(''), 3000);
      if (onRefresh) onRefresh();
    } catch (err) {
      console.error('Failed to remove player:', err);
      setErrorMsg('Failed to remove player from team.');
    } finally {
      setPlayerActionLoading(false);
    }
  };

  const handleAddPlayerToTeam = async (e) => {
    e.preventDefault();
    if (!newPlayerId) {
      setErrorMsg('Please select a player to add.');
      return;
    }
    setPlayerActionLoading(true);
    setErrorMsg('');
    try {
      await sportsAPI.updatePlayer(newPlayerId, {
        team: editingTeam.id,
        position: newPlayerPosition.trim() || 'All-Rounder',
        jersey_number: parseInt(newPlayerJersey) || 10,
      });
      const addedPlayer = propPlayers.find(p => p.id === parseInt(newPlayerId));
      const playerName = addedPlayer?.user_info?.full_name || addedPlayer?.user_info?.username || 'Player';
      setSuccessMsg(`${playerName} added to ${editingTeam.name} as ${newPlayerPosition}!`);
      setNewPlayerId('');
      setNewPlayerPosition('All-Rounder');
      setNewPlayerJersey(10);
      setTimeout(() => setSuccessMsg(''), 3000);
      if (onRefresh) onRefresh();
    } catch (err) {
      console.error('Failed to add player to team:', err);
      setErrorMsg('Failed to add player to team.');
    } finally {
      setPlayerActionLoading(false);
    }
  };

  // Filter players for editing team
  const currentTeamPlayers = editingTeam ? propPlayers.filter(p => p.team === editingTeam.id) : [];
  const availablePlayersToAdd = editingTeam ? propPlayers.filter(p => p.team !== editingTeam.id) : [];

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 1200, margin: '0 auto', paddingBottom: 40 }}>
      {/* Top Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Shield color="var(--accent-primary)" size={26} /> Team Management & Rosters
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13, margin: '4px 0 0 0' }}>
            Affiliated varsity squads, clubs, squad members, player specialities (Bowler, Wicket Keeper, Batsman), and win/loss standings
          </p>
        </div>

        {canManage && (
          <button onClick={openCreateModal} className="btn-primary" style={{ gap: 8 }}>
            <Plus size={16} /> Register New Team
          </button>
        )}
      </div>

      {/* Organization Coordinator Banner */}
      {isOrg && (
        <div style={{
          background: 'linear-gradient(135deg, rgba(139, 92, 246, 0.08), rgba(37, 99, 235, 0.05))',
          border: '1.5px solid #c4b5fd',
          borderRadius: 14,
          padding: '12px 18px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: 12,
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <Building2 size={22} color="#8b5cf6" />
            <div>
              <div style={{ fontSize: 13.5, fontWeight: 800, color: '#5b21b6' }}>
                🏢 Organization Team & Roster Authority Active
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
                {userOrg ? `Managing teams for "${userOrg.name}". ` : ''}
                You can charter additional teams, edit team names, assign players, change specialities (Bowler, Wicket Keeper, etc.), and manage squads.
              </div>
            </div>
          </div>

          <button
            onClick={openCreateModal}
            className="btn-primary"
            style={{ fontSize: 12, padding: '7px 16px', background: '#8b5cf6', borderColor: '#7c3aed' }}
          >
            <Plus size={14} /> Add Another Team
          </button>
        </div>
      )}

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

      {/* Teams Grid */}
      <div className="grid-cards-teams" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 340px), 1fr))', gap: 20 }}>
        {teams.map((team) => {
          const totalMatches = team.wins + team.losses + team.draws;
          const winRate = totalMatches > 0 ? Math.round((team.wins / totalMatches) * 100) : 0;
          
          // Players belonging to this team
          const teamRoster = propPlayers.filter(p => p.team === team.id);
          const isSquadExpanded = expandedTeamSquadId === team.id;

          return (
            <div key={team.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between', position: 'relative' }}>
              <div>
                {/* Team Card Header */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 14 }}>
                  <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
                    <img
                      src={team.logo_url || 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80'}
                      alt={team.name}
                      onError={(e) => handleImageFallback(e, 'team', team.name?.substring(0, 2).toUpperCase())}
                      style={{ width: 54, height: 54, borderRadius: 14, objectFit: 'cover', border: '2px solid var(--border-color)' }}
                    />
                    <div>
                      <h3 style={{ fontSize: 17, fontWeight: 800, margin: 0 }}>{team.name}</h3>
                      <div style={{ fontSize: 12, color: 'var(--accent-primary)', fontWeight: 700, marginTop: 2 }}>
                        ⚽ {team.sport_name}
                      </div>
                      {team.organization_name && (
                        <div style={{ fontSize: 11, color: '#8b5cf6', fontWeight: 700, display: 'flex', alignItems: 'center', gap: 4, marginTop: 2 }}>
                          <Building2 size={11} /> {team.organization_name}
                        </div>
                      )}
                    </div>
                  </div>
                </div>

                {/* Team Details & Coach Info */}
                <div style={{
                  fontSize: 12,
                  color: 'var(--text-secondary)',
                  display: 'flex',
                  flexDirection: 'column',
                  gap: 6,
                  padding: '10px 12px',
                  borderRadius: 10,
                  backgroundColor: 'var(--bg-card-subtle)',
                  border: '1px solid var(--border-color)',
                  marginBottom: 14
                }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ fontWeight: 600 }}>Appointed Coach:</span>
                    <strong style={{ color: team.coach_name ? '#059669' : 'var(--text-muted)' }}>
                      {team.coach_name ? `📋 ${team.coach_name}` : '⚠️ Unassigned'}
                    </strong>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ fontWeight: 600 }}>Team Captain:</span>
                    <strong>{team.captain_name || 'Assigned Captain'}</strong>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontWeight: 600 }}>Squad Members:</span>
                    <span className="badge badge-completed" style={{ fontSize: 10 }}>
                      {teamRoster.length} Athletes
                    </span>
                  </div>
                </div>

                {/* Squad Members Preview List */}
                <div style={{ marginBottom: 14 }}>
                  <button
                    type="button"
                    onClick={() => setExpandedTeamSquadId(isSquadExpanded ? null : team.id)}
                    style={{
                      background: 'none',
                      border: 'none',
                      color: 'var(--accent-primary)',
                      fontSize: 11.5,
                      fontWeight: 700,
                      cursor: 'pointer',
                      padding: 0,
                      display: 'flex',
                      alignItems: 'center',
                      gap: 4,
                      marginBottom: 6
                    }}
                  >
                    <Users size={13} />
                    {isSquadExpanded ? 'Hide Squad Roster' : `View ${teamRoster.length} Squad Members & Specialities`}
                  </button>

                  {isSquadExpanded && (
                    <div style={{
                      padding: '8px 10px',
                      borderRadius: 10,
                      backgroundColor: 'var(--bg-card-subtle)',
                      border: '1px solid var(--border-color)',
                      display: 'flex',
                      flexDirection: 'column',
                      gap: 6,
                      maxHeight: 140,
                      overflowY: 'auto'
                    }}>
                      {teamRoster.length > 0 ? (
                        teamRoster.map(p => {
                          const pName = p.user_info?.full_name || p.user_info?.username || 'Athlete';
                          return (
                            <div key={p.id} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: 11.5 }}>
                              <span style={{ fontWeight: 700, color: 'var(--text-primary)' }}>
                                {pName} {p.jersey_number && <span style={{ color: 'var(--accent-primary)', fontSize: 10 }}>#{p.jersey_number}</span>}
                              </span>
                              <span style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 600, background: 'var(--bg-card)', padding: '2px 6px', borderRadius: 6, border: '1px solid var(--border-color)' }}>
                                {p.position || 'All-Rounder'}
                              </span>
                            </div>
                          );
                        })
                      ) : (
                        <div style={{ fontSize: 11, color: 'var(--text-muted)', fontStyle: 'italic', textAlign: 'center', padding: '6px 0' }}>
                          No squad members assigned yet. Use "Edit Team" to add players!
                        </div>
                      )}
                    </div>
                  )}
                </div>

                {/* Standings Row */}
                <div style={{
                  display: 'grid',
                  gridTemplateColumns: 'repeat(4, 1fr)',
                  gap: 8,
                  padding: '10px',
                  backgroundColor: 'var(--bg-card-subtle)',
                  borderRadius: 10,
                  textAlign: 'center',
                  marginBottom: 14
                }}>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>MATCHES</div>
                    <div style={{ fontWeight: 800, fontFamily: 'var(--font-mono)' }}>{totalMatches}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--accent-success)', fontWeight: 700 }}>WINS</div>
                    <div style={{ fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-success)' }}>{team.wins}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--accent-danger)', fontWeight: 700 }}>LOSS</div>
                    <div style={{ fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-danger)' }}>{team.losses}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: 10, color: 'var(--text-muted)', fontWeight: 700 }}>DRAWS</div>
                    <div style={{ fontWeight: 800, fontFamily: 'var(--font-mono)' }}>{team.draws}</div>
                  </div>
                </div>

                {/* Win Rate Bar */}
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, fontWeight: 700, marginBottom: 4 }}>
                    <span style={{ color: 'var(--text-secondary)' }}>Win Rate</span>
                    <span style={{ color: 'var(--accent-primary)', fontFamily: 'var(--font-mono)' }}>{winRate}%</span>
                  </div>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div style={{ width: `${winRate}%`, height: '100%', background: 'linear-gradient(90deg, #2563eb, #3b82f6)', borderRadius: 3 }} />
                  </div>
                </div>

                {/* Action Buttons: Edit Team Details & Manage Squad */}
                <div style={{
                  display: 'flex',
                  alignItems: 'center',
                  flexWrap: 'wrap',
                  gap: 8,
                  marginTop: 16,
                  paddingTop: 12,
                  borderTop: '1px solid var(--border-color)',
                }}>
                  <button
                    type="button"
                    onClick={() => openEditModal(team, 'details')}
                    className="btn-primary"
                    style={{
                      flex: '1 1 130px',
                      justifyContent: 'center',
                      gap: 6,
                      fontSize: 12,
                      fontWeight: 700,
                      padding: '8px 10px',
                      cursor: 'pointer',
                    }}
                    title="Edit team name, sport, coach, and stats"
                  >
                    <Edit3 size={14} /> Edit Team
                  </button>

                  <button
                    type="button"
                    onClick={() => openEditModal(team, 'roster')}
                    className="btn-secondary"
                    style={{
                      flex: '1 1 130px',
                      justifyContent: 'center',
                      gap: 6,
                      fontSize: 12,
                      fontWeight: 700,
                      padding: '8px 10px',
                      cursor: 'pointer',
                      borderColor: 'var(--accent-primary)',
                      color: 'var(--accent-primary)'
                    }}
                    title="Add/remove players and change specialities"
                  >
                    <Users size={14} /> Manage Squad
                  </button>

                  {canManage && (
                    <button
                      type="button"
                      onClick={() => handleDelete(team.id, team.name)}
                      className="btn-secondary"
                      style={{
                        padding: '8px 10px',
                        fontSize: 12,
                        color: '#dc2626',
                        borderColor: '#fecaca',
                        cursor: 'pointer',
                      }}
                      title="Delete Team"
                    >
                      <Trash2 size={14} />
                    </button>
                  )}
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* CREATE TEAM MODAL */}
      {showCreateModal && (
        <div className="modal-overlay" onClick={() => setShowCreateModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 500, maxHeight: '90vh', overflowY: 'auto' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18, borderBottom: '1px solid var(--border-color)', paddingBottom: 10 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8, margin: 0 }}>
                <Shield size={18} color="var(--accent-primary)" />
                {isOrg ? 'Charter New Team for Organization' : 'Register New Sports Team'}
              </h3>
              <button onClick={() => setShowCreateModal(false)}><X size={20} /></button>
            </div>

            <form onSubmit={handleCreate} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Team Name *</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Gujarat Titans / Falcons Strikers"
                  value={form.name}
                  onChange={(e) => setForm({ ...form, name: e.target.value })}
                  style={{ width: '100%', marginTop: 4 }}
                />
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Sport / Game *</label>
                  <select
                    required
                    value={form.sport}
                    onChange={(e) => setForm({ ...form, sport: parseInt(e.target.value) || 1 })}
                    style={{ width: '100%', marginTop: 4, fontWeight: 700 }}
                  >
                    {sports.map((s) => (
                      <option key={s.id} value={s.id}>{s.name}</option>
                    ))}
                  </select>
                </div>

                {isAdmin && (
                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Organization</label>
                    <select
                      value={form.organization}
                      onChange={(e) => setForm({ ...form, organization: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    >
                      <option value="">-- No Organization --</option>
                      {organizations.map((org) => (
                        <option key={org.id} value={org.id}>{org.name}</option>
                      ))}
                    </select>
                  </div>
                )}
              </div>

              {/* Upgraded Coach Selector */}
              <div>
                <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)', marginBottom: 4, display: 'block' }}>
                  Assign Certified Head Coach
                </label>
                <select
                  value={form.coach}
                  onChange={(e) => setForm({ ...form, coach: e.target.value })}
                  style={{ width: '100%', padding: '9px 12px', borderRadius: 8, fontSize: 12.5 }}
                >
                  <option value="">-- Choose Coach (Optional) --</option>
                  {coaches.map((c) => {
                    const cId = c.coach || c.coach_user_id || c.id;
                    return (
                      <option key={cId} value={cId}>
                        📋 {c.coach_name} — {c.specialization || 'Tactical Coach'} | {c.experience_years ?? 5}y Exp ({c.win_percentage ?? 80}% Win Rate)
                      </option>
                    );
                  })}
                </select>
              </div>

              {/* Logo Presets */}
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)', marginBottom: 6, display: 'block' }}>
                  Choose Team Crest / Logo:
                </label>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
                  {presetLogos.map((preset) => (
                    <button
                      key={preset.label}
                      type="button"
                      onClick={() => setForm({ ...form, logo_url: preset.url })}
                      style={{
                        padding: '8px 10px',
                        borderRadius: 8,
                        border: form.logo_url === preset.url ? '2px solid var(--accent-primary)' : '1px solid var(--border-color)',
                        background: form.logo_url === preset.url ? 'var(--accent-primary-subtle)' : 'var(--bg-card-subtle)',
                        fontSize: 12,
                        fontWeight: 700,
                        cursor: 'pointer',
                        textAlign: 'left',
                        display: 'flex',
                        alignItems: 'center',
                        gap: 8,
                      }}
                    >
                      <img src={preset.url} alt="" style={{ width: 22, height: 22, borderRadius: 4, objectFit: 'cover' }} />
                      <span>{preset.label}</span>
                    </button>
                  ))}
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 10 }}>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Initial Wins</label>
                  <input
                    type="number"
                    min="0"
                    value={form.wins}
                    onChange={(e) => setForm({ ...form, wins: parseInt(e.target.value) || 0 })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Losses</label>
                  <input
                    type="number"
                    min="0"
                    value={form.losses}
                    onChange={(e) => setForm({ ...form, losses: parseInt(e.target.value) || 0 })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Draws</label>
                  <input
                    type="number"
                    min="0"
                    value={form.draws}
                    onChange={(e) => setForm({ ...form, draws: parseInt(e.target.value) || 0 })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                <button type="button" onClick={() => setShowCreateModal(false)} className="btn-secondary">Cancel</button>
                <button type="submit" disabled={saving} className="btn-primary">
                  <Check size={16} /> {saving ? 'Chartering Team...' : 'Register Team'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* COMPREHENSIVE EDIT TEAM & SQUAD ROSTER MODAL */}
      {showEditModal && editingTeam && (
        <div className="modal-overlay" onClick={() => setShowEditModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 650, maxHeight: '92vh', overflowY: 'auto' }}>
            {/* Modal Header */}
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16, borderBottom: '1px solid var(--border-color)', paddingBottom: 12 }}>
              <div>
                <h3 style={{ fontSize: 19, fontWeight: 900, display: 'flex', alignItems: 'center', gap: 8, margin: 0 }}>
                  <Shield size={20} color="var(--accent-primary)" /> {editingTeam.name}
                </h3>
                <span style={{ fontSize: 11.5, color: 'var(--text-secondary)' }}>
                  Manage team details, coach, players roster, and specialities (Bowler, Wicket Keeper, Batsman, etc.)
                </span>
              </div>
              <button onClick={() => setShowEditModal(false)}><X size={20} /></button>
            </div>

            {/* Modal Navigation Tabs */}
            <div style={{ display: 'flex', gap: 8, marginBottom: 18, borderBottom: '1px solid var(--border-color)', paddingBottom: 8 }}>
              <button
                type="button"
                onClick={() => setModalTab('details')}
                style={{
                  padding: '7px 16px',
                  borderRadius: 8,
                  fontWeight: 700,
                  fontSize: 12.5,
                  cursor: 'pointer',
                  border: modalTab === 'details' ? '2px solid var(--accent-primary)' : '1px solid var(--border-color)',
                  background: modalTab === 'details' ? 'var(--accent-primary)' : 'var(--bg-card-subtle)',
                  color: modalTab === 'details' ? '#ffffff' : 'var(--text-primary)',
                  display: 'flex',
                  alignItems: 'center',
                  gap: 6
                }}
              >
                <Edit3 size={14} /> Team Details & Standings
              </button>

              <button
                type="button"
                onClick={() => setModalTab('roster')}
                style={{
                  padding: '7px 16px',
                  borderRadius: 8,
                  fontWeight: 700,
                  fontSize: 12.5,
                  cursor: 'pointer',
                  border: modalTab === 'roster' ? '2px solid var(--accent-primary)' : '1px solid var(--border-color)',
                  background: modalTab === 'roster' ? 'var(--accent-primary)' : 'var(--bg-card-subtle)',
                  color: modalTab === 'roster' ? '#ffffff' : 'var(--text-primary)',
                  display: 'flex',
                  alignItems: 'center',
                  gap: 6
                }}
              >
                <Users size={14} /> Squad Members & Specialities ({currentTeamPlayers.length})
              </button>
            </div>

            {/* TAB 1: TEAM DETAILS */}
            {modalTab === 'details' && (
              <form onSubmit={handleUpdate} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Team Name *</label>
                  <input
                    type="text"
                    required
                    placeholder="Update team name"
                    value={form.name}
                    onChange={(e) => setForm({ ...form, name: e.target.value })}
                    style={{ width: '100%', marginTop: 4 }}
                  />
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Sport / Game *</label>
                    <select
                      required
                      value={form.sport}
                      onChange={(e) => setForm({ ...form, sport: parseInt(e.target.value) || 1 })}
                      style={{ width: '100%', marginTop: 4, fontWeight: 700 }}
                    >
                      {sports.map((s) => (
                        <option key={s.id} value={s.id}>{s.name}</option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)' }}>Organization</label>
                    <select
                      value={form.organization}
                      onChange={(e) => setForm({ ...form, organization: e.target.value })}
                      style={{ width: '100%', marginTop: 4 }}
                    >
                      <option value="">-- No Organization --</option>
                      {organizations.map((org) => (
                        <option key={org.id} value={org.id}>{org.name}</option>
                      ))}
                    </select>
                  </div>
                </div>

                {/* Upgraded Coach Selector */}
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-primary)', marginBottom: 4, display: 'block' }}>
                    Assigned Certified Coach
                  </label>
                  <select
                    value={form.coach}
                    onChange={(e) => setForm({ ...form, coach: e.target.value })}
                    style={{ width: '100%', padding: '9px 12px', borderRadius: 8, fontSize: 12.5 }}
                  >
                    <option value="">-- None / Unassigned --</option>
                    {coaches.map((c) => {
                      const cId = c.coach || c.coach_user_id || c.id;
                      return (
                        <option key={cId} value={cId}>
                          📋 {c.coach_name} — {c.specialization || 'Tactical Coach'} | {c.experience_years ?? 5}y Exp ({c.win_percentage ?? 80}% Win Rate)
                        </option>
                      );
                    })}
                  </select>
                </div>

                {/* Logo Presets */}
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)', marginBottom: 6, display: 'block' }}>
                    Update Logo Crest Preset:
                  </label>
                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
                    {presetLogos.map((preset) => (
                      <button
                        key={preset.label}
                        type="button"
                        onClick={() => setForm({ ...form, logo_url: preset.url })}
                        style={{
                          padding: '8px 10px',
                          borderRadius: 8,
                          border: form.logo_url === preset.url ? '2px solid var(--accent-primary)' : '1px solid var(--border-color)',
                          background: form.logo_url === preset.url ? 'var(--accent-primary-subtle)' : 'var(--bg-card-subtle)',
                          fontSize: 12,
                          fontWeight: 700,
                          cursor: 'pointer',
                          textAlign: 'left',
                          display: 'flex',
                          alignItems: 'center',
                          gap: 8,
                        }}
                      >
                        <img src={preset.url} alt="" style={{ width: 22, height: 22, borderRadius: 4, objectFit: 'cover' }} />
                        <span>{preset.label}</span>
                      </button>
                    ))}
                  </div>
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 10 }}>
                  <div>
                    <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Wins</label>
                    <input
                      type="number"
                      min="0"
                      value={form.wins}
                      onChange={(e) => setForm({ ...form, wins: parseInt(e.target.value) || 0 })}
                      style={{ width: '100%' }}
                    />
                  </div>
                  <div>
                    <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Losses</label>
                    <input
                      type="number"
                      min="0"
                      value={form.losses}
                      onChange={(e) => setForm({ ...form, losses: parseInt(e.target.value) || 0 })}
                      style={{ width: '100%' }}
                    />
                  </div>
                  <div>
                    <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Draws</label>
                    <input
                      type="number"
                      min="0"
                      value={form.draws}
                      onChange={(e) => setForm({ ...form, draws: parseInt(e.target.value) || 0 })}
                      style={{ width: '100%' }}
                    />
                  </div>
                </div>

                <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                  <button type="button" onClick={() => setShowEditModal(false)} className="btn-secondary">Cancel</button>
                  <button type="submit" disabled={saving} className="btn-primary">
                    <Check size={16} /> {saving ? 'Saving Changes...' : 'Save Team Details'}
                  </button>
                </div>
              </form>
            )}

            {/* TAB 2: SQUAD MEMBERS, ADD/REMOVE & SPECIALITIES */}
            {modalTab === 'roster' && (
              <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
                {/* 1. Add New Player Form */}
                <div style={{
                  padding: '14px',
                  borderRadius: 12,
                  backgroundColor: 'rgba(37, 99, 235, 0.05)',
                  border: '1.5px solid rgba(37, 99, 235, 0.25)',
                }}>
                  <div style={{ fontSize: 13, fontWeight: 800, color: 'var(--accent-primary)', display: 'flex', alignItems: 'center', gap: 6, marginBottom: 10 }}>
                    <UserPlus size={16} /> Add Athlete to Team Squad
                  </div>

                  <form onSubmit={handleAddPlayerToTeam} style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                    <div>
                      <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-muted)', marginBottom: 4, display: 'block' }}>
                        Select Player *
                      </label>
                      <select
                        required
                        value={newPlayerId}
                        onChange={(e) => setNewPlayerId(e.target.value)}
                        style={{ width: '100%', fontSize: 12.5 }}
                      >
                        <option value="">-- Choose Athlete to Add to {editingTeam.name} --</option>
                        {availablePlayersToAdd.map(p => {
                          const pName = p.user_info?.full_name || p.user_info?.username || 'Athlete';
                          const curTeam = p.team_name ? `(Current: ${p.team_name})` : '(Free Agent)';
                          return (
                            <option key={p.id} value={p.id}>
                              👤 {pName} {curTeam} — Speciality: {p.position || 'Player'}
                            </option>
                          );
                        })}
                      </select>
                    </div>

                    <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: 10 }}>
                      <div>
                        <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-muted)', marginBottom: 4, display: 'block' }}>
                          Speciality / Role (e.g. Wicket Keeper, Bowler, Batsman) *
                        </label>
                        <input
                          type="text"
                          required
                          list="speciality-presets"
                          placeholder="e.g. Wicket Keeper / Fast Bowler"
                          value={newPlayerPosition}
                          onChange={(e) => setNewPlayerPosition(e.target.value)}
                          style={{ width: '100%' }}
                        />
                        <datalist id="speciality-presets">
                          {specialityPresets.map(sp => (
                            <option key={sp} value={sp} />
                          ))}
                        </datalist>
                      </div>

                      <div>
                        <label style={{ fontSize: 11.5, fontWeight: 700, color: 'var(--text-muted)', marginBottom: 4, display: 'block' }}>
                          Jersey #
                        </label>
                        <input
                          type="number"
                          min="1"
                          max="999"
                          value={newPlayerJersey}
                          onChange={(e) => setNewPlayerJersey(e.target.value)}
                          style={{ width: '100%' }}
                        />
                      </div>
                    </div>

                    <button
                      type="submit"
                      disabled={playerActionLoading || !newPlayerId}
                      className="btn-primary"
                      style={{ justifyContent: 'center', marginTop: 4, padding: '9px 14px', fontSize: 12.5 }}
                    >
                      <UserPlus size={15} /> {playerActionLoading ? 'Adding to Squad...' : `Add to ${editingTeam.name} Squad`}
                    </button>
                  </form>
                </div>

                {/* 2. Current Squad Members List with Speciality Edit & Remove */}
                <div>
                  <div style={{ fontSize: 13, fontWeight: 800, color: 'var(--text-primary)', marginBottom: 10, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                    <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                      <Users size={16} color="var(--accent-primary)" />
                      Current Team Members ({currentTeamPlayers.length})
                    </span>
                    <span style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                      Edit speciality/position and click Save, or Remove
                    </span>
                  </div>

                  {currentTeamPlayers.length > 0 ? (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                      {currentTeamPlayers.map((player) => {
                        const playerName = player.user_info?.full_name || player.user_info?.username || 'Athlete';
                        return (
                          <PlayerRosterItem
                            key={player.id}
                            player={player}
                            playerName={playerName}
                            specialityPresets={specialityPresets}
                            onSaveSpeciality={handleUpdatePlayerSpeciality}
                            onRemove={handleRemovePlayerFromTeam}
                            loading={playerActionLoading}
                          />
                        );
                      })}
                    </div>
                  ) : (
                    <div style={{
                      padding: '24px 16px',
                      borderRadius: 12,
                      backgroundColor: 'var(--bg-card-subtle)',
                      border: '1px dashed var(--border-color)',
                      textAlign: 'center',
                      color: 'var(--text-muted)',
                      fontSize: 13
                    }}>
                      No athletes currently in this squad. Select an athlete above to add them to {editingTeam.name}!
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

// Subcomponent for each player in the team roster editor
function PlayerRosterItem({ player, playerName, specialityPresets, onSaveSpeciality, onRemove, loading }) {
  const [position, setPosition] = useState(player.position || 'All-Rounder');
  const [jersey, setJersey] = useState(player.jersey_number ?? 10);
  const [hasChanged, setHasChanged] = useState(false);

  const handlePositionChange = (val) => {
    setPosition(val);
    setHasChanged(true);
  };

  const handleJerseyChange = (val) => {
    setJersey(val);
    setHasChanged(true);
  };

  const handleSave = () => {
    onSaveSpeciality(player.id, position, jersey);
    setHasChanged(false);
  };

  return (
    <div style={{
      padding: '10px 14px',
      borderRadius: 10,
      backgroundColor: 'var(--bg-card-subtle)',
      border: '1px solid var(--border-color)',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'space-between',
      flexWrap: 'wrap',
      gap: 10,
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 10, minWidth: 160 }}>
        <div style={{
          width: 36,
          height: 36,
          borderRadius: '50%',
          backgroundColor: '#eff6ff',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontWeight: 800,
          color: 'var(--accent-primary)',
          fontSize: 12,
          border: '1.5px solid #bfdbfe'
        }}>
          #{jersey || '10'}
        </div>
        <div>
          <div style={{ fontWeight: 800, fontSize: 13.5, color: 'var(--text-primary)' }}>
            {playerName}
          </div>
          <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>
            {player.sport_name || 'Athletics'}
          </div>
        </div>
      </div>

      {/* Speciality Dropdown & Input */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 8, flex: 1, minWidth: 220 }}>
        <input
          type="text"
          list={`presets-${player.id}`}
          value={position}
          onChange={(e) => handlePositionChange(e.target.value)}
          placeholder="Speciality (e.g. Wicket Keeper, Bowler)"
          style={{ flex: 1, height: 34, fontSize: 12 }}
        />
        <datalist id={`presets-${player.id}`}>
          {specialityPresets.map(sp => (
            <option key={sp} value={sp} />
          ))}
        </datalist>

        <input
          type="number"
          min="1"
          max="999"
          value={jersey}
          onChange={(e) => handleJerseyChange(e.target.value)}
          title="Jersey Number"
          style={{ width: 60, height: 34, fontSize: 12, textAlign: 'center' }}
        />
      </div>

      {/* Action Buttons: Save & Remove */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
        {hasChanged && (
          <button
            type="button"
            onClick={handleSave}
            disabled={loading}
            className="btn-primary"
            style={{ padding: '6px 10px', fontSize: 11.5, gap: 4 }}
            title="Save speciality changes"
          >
            <Check size={13} /> Save
          </button>
        )}

        <button
          type="button"
          onClick={() => onRemove(player.id, playerName)}
          disabled={loading}
          style={{
            padding: '6px 8px',
            borderRadius: 6,
            border: '1px solid #fecaca',
            backgroundColor: 'transparent',
            color: '#dc2626',
            cursor: 'pointer',
            display: 'flex',
            alignItems: 'center',
            gap: 4,
            fontSize: 11,
            fontWeight: 700
          }}
          title={`Remove ${playerName} from team`}
        >
          <UserMinus size={13} /> Remove
        </button>
      </div>
    </div>
  );
}
