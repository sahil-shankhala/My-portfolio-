import React, { useState, useEffect, useMemo } from 'react';
import { sportsAPI } from '../api';
import {
  UserCheck, Shield, Star, Trophy, Award, Phone, Mail, Check,
  CheckCircle2, Clock, ThumbsUp, ArrowRight, User, AlertCircle, XCircle,
  Search, Filter, Sparkles, ChevronDown, ChevronUp, MessageSquare,
  PlusCircle, X
} from 'lucide-react';
import { handleImageFallback } from '../imageHelper';

export default function ManageCoachesView({
  coaches: propCoaches = [],
  organizations = [],
  teams: propTeams = [],
  sports = [],
  user,
  onRefresh
}) {
  const [coachesList, setCoachesList] = useState(propCoaches);
  const [teamsList, setTeamsList] = useState(propTeams);
  const [loading, setLoading] = useState(false);
  const [submittingId, setSubmittingId] = useState(null);
  const [assigningTeamId, setAssigningTeamId] = useState(null);
  const [successMsg, setSuccessMsg] = useState('');
  const [errorMsg, setErrorMsg] = useState('');

  // Search & Filter controls
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedSport, setSelectedSport] = useState('ALL');
  const [sortBy, setSortBy] = useState('win_rate'); // 'win_rate', 'experience', 'championships'
  const [expandedReviewsId, setExpandedReviewsId] = useState(null);

  // Load coaches & teams fresh from API
  const loadData = async () => {
    try {
      setLoading(true);
      const [coachRes, teamRes] = await Promise.allSettled([
        sportsAPI.getCoachHistory(),
        sportsAPI.getTeams(),
      ]);
      if (coachRes.status === 'fulfilled' && Array.isArray(coachRes.value.data)) {
        setCoachesList(coachRes.value.data);
      }
      if (teamRes.status === 'fulfilled' && Array.isArray(teamRes.value.data)) {
        setTeamsList(teamRes.value.data);
      }
    } catch (e) {
      console.error('Failed to load coach histories or teams:', e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (propCoaches && propCoaches.length > 0) setCoachesList(propCoaches);
    if (propTeams && propTeams.length > 0) setTeamsList(propTeams);
  }, [propCoaches, propTeams]);

  useEffect(() => {
    if (!propCoaches || propCoaches.length === 0 || !propTeams || propTeams.length === 0) {
      loadData();
    }
  }, []);

  // Identify Organization for current logged-in user
  const currentOrg = organizations.find(
    o => o.coordinator === user?.id || o.coordinator_username === user?.username
  ) || organizations[0];

  const appointedCoachId = currentOrg?.selected_coach;
  const appointedCoachName = currentOrg?.selected_coach_name;

  // Filtered & Sorted coaches list
  const filteredCoaches = useMemo(() => {
    let list = [...coachesList];

    // Search query
    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase().trim();
      list = list.filter(c =>
        (c.coach_name || '').toLowerCase().includes(q) ||
        (c.specialization || '').toLowerCase().includes(q) ||
        (c.coach_username || '').toLowerCase().includes(q)
      );
    }

    // Sport filter
    if (selectedSport !== 'ALL') {
      const sportLower = selectedSport.toLowerCase();
      list = list.filter(c =>
        (c.specialization || '').toLowerCase().includes(sportLower)
      );
    }

    // Sort order
    if (sortBy === 'win_rate') {
      list.sort((a, b) => (Number(b.win_percentage) || 0) - (Number(a.win_percentage) || 0));
    } else if (sortBy === 'experience') {
      list.sort((a, b) => (b.experience_years || 0) - (a.experience_years || 0));
    } else if (sortBy === 'championships') {
      list.sort((a, b) => (b.winners_count || 0) - (a.winners_count || 0));
    }

    return list;
  }, [coachesList, searchQuery, selectedSport, sortBy]);

  // Appoint coach as Head Coach of Organization
  const handleAppointCoach = async (coachRecord) => {
    if (!currentOrg) {
      setErrorMsg('No organization found associated with your account.');
      return;
    }

    const coachUserId = (typeof coachRecord.coach === 'object' && coachRecord.coach !== null ? coachRecord.coach.id : coachRecord.coach) || coachRecord.coach_user_id || coachRecord.id;
    setSubmittingId(coachUserId);
    setErrorMsg('');
    setSuccessMsg('');

    try {
      await sportsAPI.assignOrganizationCoach(currentOrg.id, coachUserId);
      setSuccessMsg(`Coach ${coachRecord.coach_name || 'selected'} appointed as Head Coach for ${currentOrg.name}!`);
      await loadData();
      if (onRefresh) onRefresh();
      setTimeout(() => setSuccessMsg(''), 5000);
    } catch (err) {
      console.error('Failed to appoint coach:', err);
      const errDetail = err.response?.data?.error || err.message || 'Failed to appoint coach';
      setErrorMsg(`Error: ${errDetail}`);
    } finally {
      setSubmittingId(null);
    }
  };

  const handleUnappointCoach = async () => {
    if (!currentOrg) return;
    setSubmittingId('unappoint');
    setErrorMsg('');
    setSuccessMsg('');

    try {
      await sportsAPI.assignOrganizationCoach(currentOrg.id, null);
      setSuccessMsg(`Coach unappointed from ${currentOrg.name}.`);
      await loadData();
      if (onRefresh) onRefresh();
      setTimeout(() => setSuccessMsg(''), 4000);
    } catch (err) {
      console.error('Failed to unappoint coach:', err);
      setErrorMsg(`Error: ${err.response?.data?.error || err.message}`);
    } finally {
      setSubmittingId(null);
    }
  };

  // ASSIGN COACH TO A TEAM
  const handleAssignToTeam = async (coachUserId, teamId, coachName) => {
    if (!teamId) return;
    setAssigningTeamId(teamId);
    setErrorMsg('');
    setSuccessMsg('');

    const targetTeam = teamsList.find(t => t.id === teamId);
    const teamTitle = targetTeam ? targetTeam.name : `Team #${teamId}`;

    try {
      // 1. Optimistic update: Update local state immediately so badge appears instantly on card
      setTeamsList(prev => prev.map(t => t.id === teamId ? { ...t, coach: coachUserId, coach_name: coachName } : t));

      // 2. Call backend API to persist assignment
      await sportsAPI.updateTeam(teamId, { coach: coachUserId });
      setSuccessMsg(`✅ ${coachName || 'Coach'} has been successfully assigned to ${teamTitle}!`);

      // 3. Refresh data from server to keep everything in sync
      const [freshTeams, freshCoaches] = await Promise.all([
        sportsAPI.getTeams(),
        sportsAPI.getCoachHistory()
      ]);
      if (Array.isArray(freshTeams.data)) setTeamsList(freshTeams.data);
      if (Array.isArray(freshCoaches.data)) setCoachesList(freshCoaches.data);

      if (onRefresh) onRefresh();
      setTimeout(() => setSuccessMsg(''), 5000);
    } catch (err) {
      console.error('Failed to assign coach to team:', err);
      setErrorMsg('Failed to update team coach. Please verify permissions.');
      // Revert if failed
      loadData();
    } finally {
      setAssigningTeamId(null);
    }
  };

  // REMOVE / UNASSIGN COACH FROM A TEAM
  const handleRemoveCoachFromTeam = async (teamId, teamName, coachName) => {
    if (!window.confirm(`Unassign ${coachName || 'coach'} from ${teamName}?`)) return;
    setAssigningTeamId(teamId);
    setErrorMsg('');
    setSuccessMsg('');

    try {
      // Optimistic update
      setTeamsList(prev => prev.map(t => t.id === teamId ? { ...t, coach: null, coach_name: null } : t));

      await sportsAPI.updateTeam(teamId, { coach: null });
      setSuccessMsg(`Coach unassigned from ${teamName}.`);

      const [freshTeams, freshCoaches] = await Promise.all([
        sportsAPI.getTeams(),
        sportsAPI.getCoachHistory()
      ]);
      if (Array.isArray(freshTeams.data)) setTeamsList(freshTeams.data);
      if (Array.isArray(freshCoaches.data)) setCoachesList(freshCoaches.data);

      if (onRefresh) onRefresh();
      setTimeout(() => setSuccessMsg(''), 4000);
    } catch (err) {
      console.error('Failed to unassign coach from team:', err);
      setErrorMsg('Failed to unassign coach from team.');
      loadData();
    } finally {
      setAssigningTeamId(null);
    }
  };

  // Find the currently appointed head coach object
  const appointedCoachObj = coachesList.find(c => {
    const cid = (typeof c.coach === 'object' && c.coach !== null ? c.coach.id : c.coach) || c.coach_user_id || c.id;
    return cid === appointedCoachId;
  });

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 1200, margin: '0 auto', paddingBottom: 40 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <UserCheck color="var(--accent-primary)" size={28} /> Organization Coach Selection & Track Record
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13, margin: '4px 0 0 0' }}>
            Filter certified coaches by sport specialization, view assigned teams, appoint as Head Coach, or assign directly to specific teams.
          </p>
        </div>

        {currentOrg && (
          <div style={{
            padding: '8px 16px',
            borderRadius: 12,
            background: 'var(--bg-card)',
            border: '1.5px solid var(--border-color)',
            fontSize: 12.5,
            fontWeight: 700
          }}>
            🏢 Managed Organization: <strong style={{ color: 'var(--accent-primary)' }}>{currentOrg.name}</strong>
          </div>
        )}
      </div>

      {/* Appointed Coach Spotlight Banner */}
      <div style={{
        padding: '16px 20px',
        borderRadius: 14,
        backgroundColor: appointedCoachId ? 'rgba(16, 185, 129, 0.08)' : 'rgba(245, 158, 11, 0.08)',
        border: `1.5px solid ${appointedCoachId ? '#10b981' : '#f59e0b'}`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: 16,
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          {appointedCoachId ? (
            <div style={{ width: 44, height: 44, borderRadius: '50%', backgroundColor: '#dcfce7', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <CheckCircle2 size={24} color="#10b981" />
            </div>
          ) : (
            <div style={{ width: 44, height: 44, borderRadius: '50%', backgroundColor: '#fef3c7', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <AlertCircle size={24} color="#f59e0b" />
            </div>
          )}
          <div>
            <div style={{ fontWeight: 800, fontSize: 14, color: 'var(--text-primary)' }}>
              {appointedCoachId ? (
                <span>
                  Appointed Organization Head Coach: <strong style={{ color: '#10b981' }}>{appointedCoachName || appointedCoachObj?.coach_name || 'Assigned Coach'}</strong>
                  {appointedCoachObj?.specialization && (
                    <span style={{ fontSize: 12, color: 'var(--text-muted)', marginLeft: 8 }}>
                      • {appointedCoachObj.specialization}
                    </span>
                  )}
                </span>
              ) : (
                <span style={{ color: '#b45309' }}>
                  No head coach currently appointed for {currentOrg?.name || 'your Organization'}.
                </span>
              )}
            </div>
            <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginTop: 2 }}>
              {appointedCoachId ?
                'This coach is authorized to submit equipment requirements, conduct player evaluations, and record match attendance for your organization.' :
                'Choose a certified coach below and click "Appoint as Head Coach" or assign them to your teams.'}
            </div>
          </div>
        </div>

        {appointedCoachId && (
          <button
            onClick={handleUnappointCoach}
            disabled={submittingId === 'unappoint'}
            className="btn-secondary"
            style={{ fontSize: 12, padding: '7px 16px', color: '#ef4444', borderColor: '#ef4444' }}
          >
            {submittingId === 'unappoint' ? 'Removing...' : 'Unappoint Coach'}
          </button>
        )}
      </div>

      {/* Notifications */}
      {successMsg && (
        <div style={{ padding: '12px 16px', borderRadius: 10, backgroundColor: '#ecfdf5', color: '#065f46', border: '1px solid #a7f3d0', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}>
          <CheckCircle2 size={16} color="#059669" /> {successMsg}
        </div>
      )}
      {errorMsg && (
        <div style={{ padding: '12px 16px', borderRadius: 10, backgroundColor: '#fef2f2', color: '#991b1b', border: '1px solid #fecaca', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}>
          <XCircle size={16} color="#dc2626" /> {errorMsg}
        </div>
      )}

      {/* Upgraded Search, Filter & Sort Controls */}
      <div style={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: 12,
        padding: '12px 16px',
        backgroundColor: 'var(--bg-card)',
        borderRadius: 14,
        border: '1px solid var(--border-color)',
      }}>
        {/* Search Input */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, flex: 1, minWidth: 220, position: 'relative' }}>
          <Search size={16} color="var(--text-muted)" style={{ position: 'absolute', left: 12 }} />
          <input
            type="text"
            placeholder="Search coach by name or specialization..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            style={{ width: '100%', paddingLeft: 36, height: 38 }}
          />
        </div>

        {/* Sport Specialization Filter */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
          <Filter size={15} color="var(--text-muted)" />
          <select
            value={selectedSport}
            onChange={(e) => setSelectedSport(e.target.value)}
            style={{ height: 38, fontSize: 12.5 }}
          >
            <option value="ALL">All Sports / Specializations</option>
            {sports.map(s => (
              <option key={s.id} value={s.name}>{s.name}</option>
            ))}
          </select>
        </div>

        {/* Sort Dropdown */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
          <span style={{ fontSize: 12, color: 'var(--text-muted)', fontWeight: 600 }}>Sort By:</span>
          <select
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            style={{ height: 38, fontSize: 12.5 }}
          >
            <option value="win_rate">Highest Win Rate %</option>
            <option value="experience">Years of Experience</option>
            <option value="championships">Championships Won</option>
          </select>
        </div>
      </div>

      {/* Upgraded Coach Cards Grid */}
      <div className="grid-cards-coaches" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 340px), 1fr))', gap: 20 }}>
        {filteredCoaches.map((c) => {
          // Resolve exact user ID for this coach
          const coachUserId = (typeof c.coach === 'object' && c.coach !== null ? c.coach.id : c.coach) || c.coach_user_id || c.id;
          const isSelected = appointedCoachId === coachUserId;
          const reviews = Array.isArray(c.reviews_data) ? c.reviews_data : (Array.isArray(c.reviews) ? c.reviews : []);
          const isReviewsOpen = expandedReviewsId === c.id;
          const winRateNum = Number(c.win_percentage) || 80;

          // Find ALL teams currently assigned to this coach
          const assignedTeamsFromList = teamsList.filter(t => t.coach === coachUserId);
          // Also merge with c.assigned_teams if present
          const assignedTeamIds = new Set(assignedTeamsFromList.map(t => t.id));
          const allAssignedTeams = [...assignedTeamsFromList];
          if (Array.isArray(c.assigned_teams)) {
            c.assigned_teams.forEach(at => {
              if (!assignedTeamIds.has(at.id)) {
                allAssignedTeams.push(at);
                assignedTeamIds.add(at.id);
              }
            });
          }

          return (
            <div
              key={c.id}
              className="card"
              style={{
                border: isSelected ? '2px solid #10b981' : '1px solid var(--border-color)',
                boxShadow: isSelected ? '0 0 0 2px rgba(16, 185, 129, 0.2)' : 'var(--shadow-sm)',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
              }}
            >
              <div>
                {/* Coach Header */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 14 }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                    <img
                      src={c.avatar_url || 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=200&q=80'}
                      alt={c.coach_name}
                      onError={(e) => handleImageFallback(e, 'coach', (c.coach_name || 'CH').substring(0, 2).toUpperCase())}
                      style={{ width: 56, height: 56, borderRadius: '50%', objectFit: 'cover', border: '2.5px solid var(--accent-primary)' }}
                    />
                    <div>
                      <h3 style={{ fontSize: 18, fontWeight: 900, margin: 0, color: 'var(--text-primary)' }}>
                        {c.coach_name}
                      </h3>
                      <div style={{ fontSize: 12, color: 'var(--accent-primary)', fontWeight: 700, marginTop: 2 }}>
                        {c.specialization || 'Head Coach'}
                      </div>
                      <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                        ⭐ {c.experience_years ?? 5} Years Certified Experience
                      </div>
                    </div>
                  </div>

                  {isSelected && (
                    <span style={{ fontSize: 11, fontWeight: 800, padding: '4px 10px', borderRadius: 12, backgroundColor: '#dcfce7', color: '#15803d', display: 'flex', alignItems: 'center', gap: 4 }}>
                      <Check size={12} /> Org Head Coach
                    </span>
                  )}
                </div>

                {/* CURRENTLY ASSIGNED TEAMS BADGE SECTION */}
                <div style={{
                  padding: '9px 12px',
                  borderRadius: 10,
                  backgroundColor: allAssignedTeams.length > 0 ? 'rgba(37, 99, 235, 0.07)' : 'var(--bg-card-subtle)',
                  border: allAssignedTeams.length > 0 ? '1.5px solid rgba(37, 99, 235, 0.3)' : '1px solid var(--border-color)',
                  marginBottom: 14,
                }}>
                  <div style={{
                    fontSize: 11,
                    fontWeight: 800,
                    color: allAssignedTeams.length > 0 ? 'var(--accent-primary)' : 'var(--text-muted)',
                    textTransform: 'uppercase',
                    marginBottom: 5,
                    display: 'flex',
                    alignItems: 'center',
                    gap: 6
                  }}>
                    <Shield size={13} color="var(--accent-primary)" />
                    Assigned Teams ({allAssignedTeams.length}):
                  </div>

                  {allAssignedTeams.length > 0 ? (
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                      {allAssignedTeams.map(t => (
                        <span
                          key={t.id}
                          style={{
                            fontSize: 11.5,
                            fontWeight: 800,
                            padding: '3px 9px',
                            borderRadius: 6,
                            backgroundColor: '#2563eb',
                            color: '#ffffff',
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: 6,
                            boxShadow: '0 1px 3px rgba(0,0,0,0.1)'
                          }}
                        >
                          🛡️ {t.name} {t.sport_name && `(${t.sport_name})`}
                          <button
                            type="button"
                            onClick={(e) => {
                              e.stopPropagation();
                              handleRemoveCoachFromTeam(t.id, t.name, c.coach_name);
                            }}
                            title={`Unassign ${c.coach_name} from ${t.name}`}
                            style={{
                              background: 'rgba(255,255,255,0.25)',
                              border: 'none',
                              color: '#ffffff',
                              cursor: 'pointer',
                              borderRadius: '50%',
                              width: 16,
                              height: 16,
                              display: 'flex',
                              alignItems: 'center',
                              justifyContent: 'center',
                              fontSize: 11,
                              fontWeight: 900,
                              marginLeft: 2,
                            }}
                          >
                            ✕
                          </button>
                        </span>
                      ))}
                    </div>
                  ) : (
                    <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontStyle: 'italic' }}>
                      Not currently assigned to any team. Choose a team below to assign!
                    </div>
                  )}
                </div>

                {/* Coaching Track Record Metrics from DB */}
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 8, marginBottom: 12 }}>
                  <div style={{ padding: '10px 8px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center', border: '1px solid var(--border-color)' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>Teams Led</div>
                    <div style={{ fontSize: 16, fontWeight: 900, color: 'var(--accent-primary)', marginTop: 2 }}>
                      {c.teams_led_count ?? 0}
                    </div>
                  </div>
                  <div style={{ padding: '10px 8px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center', border: '1px solid var(--border-color)' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>Championships</div>
                    <div style={{ fontSize: 16, fontWeight: 900, color: '#f59e0b', marginTop: 2 }}>
                      🏆 {c.winners_count ?? 0}
                    </div>
                  </div>
                  <div style={{ padding: '10px 8px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center', border: '1px solid var(--border-color)' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>Win Rate</div>
                    <div style={{ fontSize: 16, fontWeight: 900, color: winRateNum >= 75 ? '#10b981' : '#2563eb', marginTop: 2 }}>
                      {winRateNum}%
                    </div>
                  </div>
                </div>

                {/* Win Rate Progress Bar */}
                <div style={{ marginBottom: 14 }}>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div
                      style={{
                        width: `${winRateNum}%`,
                        height: '100%',
                        background: winRateNum >= 75 ? 'linear-gradient(90deg, #10b981, #34d399)' : 'linear-gradient(90deg, #2563eb, #60a5fa)',
                        borderRadius: 3
                      }}
                    />
                  </div>
                </div>

                {/* Reviews Toggle & List */}
                {reviews.length > 0 && (
                  <div style={{ marginBottom: 14 }}>
                    <button
                      type="button"
                      onClick={() => setExpandedReviewsId(isReviewsOpen ? null : c.id)}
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
                        gap: 4
                      }}
                    >
                      <MessageSquare size={13} />
                      {isReviewsOpen ? 'Hide Verified Reviews' : `Show ${reviews.length} Verified Athlete Reviews`}
                      {isReviewsOpen ? <ChevronUp size={13} /> : <ChevronDown size={13} />}
                    </button>

                    {isReviewsOpen && (
                      <div style={{
                        marginTop: 8,
                        padding: '10px 12px',
                        borderRadius: 10,
                        backgroundColor: 'var(--bg-card-subtle)',
                        border: '1px solid var(--border-color)',
                        display: 'flex',
                        flexDirection: 'column',
                        gap: 8,
                        maxHeight: 160,
                        overflowY: 'auto'
                      }}>
                        {reviews.map((r, idx) => (
                          <div key={idx} style={{ fontSize: 11.5, borderBottom: idx < reviews.length - 1 ? '1px solid var(--border-color)' : 'none', paddingBottom: 6 }}>
                            <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, color: 'var(--text-primary)' }}>
                              <span>{r.author || r.reviewer || 'Varsity Athlete'}</span>
                              <span style={{ color: '#f59e0b' }}>{'★'.repeat(r.rating || 5)}</span>
                            </div>
                            <div style={{ color: 'var(--text-secondary)', marginTop: 2, fontStyle: 'italic' }}>
                              "{r.comment || r.feedback || 'Outstanding training regimen and tactical preparation.'}"
                            </div>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                )}
              </div>

              {/* ACTION FOOTER */}
              <div style={{ display: 'flex', flexDirection: 'column', gap: 10, paddingTop: 12, borderTop: '1px solid var(--border-color)' }}>
                {/* 1. Appoint as Org Head Coach */}
                {isSelected ? (
                  <div style={{ fontSize: 12, color: '#15803d', fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6, justifyContent: 'center', padding: '6px 0' }}>
                    <CheckCircle2 size={15} color="#16a34a" /> Currently Appointed as Organization Head Coach
                  </div>
                ) : (
                  <button
                    onClick={() => handleAppointCoach(c)}
                    disabled={submittingId === coachUserId}
                    className="btn-primary"
                    style={{ justifyContent: 'center', padding: '9px 14px', fontSize: 12.5 }}
                  >
                    {submittingId === coachUserId ? 'Appointing Coach...' : `Appoint as Head Coach (${currentOrg?.name || 'Organization'})`}
                  </button>
                )}

                {/* 2. Direct Assign to Team Selector */}
                {teamsList.length > 0 && (
                  <div style={{
                    padding: '8px 10px',
                    borderRadius: 8,
                    backgroundColor: 'var(--bg-card-subtle)',
                    border: '1px solid var(--border-color)',
                    display: 'flex',
                    flexDirection: 'column',
                    gap: 6
                  }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--text-primary)', display: 'flex', alignItems: 'center', gap: 5 }}>
                      <Shield size={12} color="var(--accent-primary)" />
                      Assign Coach to Team:
                    </div>

                    <div style={{ display: 'flex', gap: 6 }}>
                      <select
                        id={`team-select-${c.id}`}
                        defaultValue=""
                        style={{ fontSize: 11.5, padding: '5px 8px', flex: 1, borderRadius: 6, height: 32 }}
                      >
                        <option value="">-- Choose Team to Assign --</option>
                        {teamsList.map(t => {
                          const isAssigned = t.coach === coachUserId;
                          return (
                            <option key={t.id} value={t.id} disabled={isAssigned}>
                              {t.name} ({t.sport_name}) {isAssigned ? '✓ (Currently Assigned)' : t.coach_name ? `(Current: ${t.coach_name})` : ''}
                            </option>
                          );
                        })}
                      </select>

                      <button
                        type="button"
                        onClick={() => {
                          const el = document.getElementById(`team-select-${c.id}`);
                          if (el && el.value) {
                            handleAssignToTeam(coachUserId, parseInt(el.value), c.coach_name);
                            el.value = '';
                          } else {
                            setErrorMsg('Please select a team from the dropdown to assign.');
                          }
                        }}
                        disabled={assigningTeamId !== null}
                        className="btn-primary"
                        style={{ padding: '4px 12px', fontSize: 11.5, fontWeight: 800, whiteSpace: 'nowrap', height: 32 }}
                      >
                        {assigningTeamId !== null ? 'Saving...' : 'Assign'}
                      </button>
                    </div>
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
