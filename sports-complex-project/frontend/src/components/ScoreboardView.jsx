import React, { useState } from 'react';
import confetti from 'canvas-confetti';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  Trophy, Radio, Play, CheckCircle2, Flame, Award, Clock,
  PlusCircle, RefreshCw, AlertCircle, Share2, Sparkles, User, Plus, X, Check
} from 'lucide-react';

export default function ScoreboardView({ matches, user, onRefresh }) {
  const [selectedSport, setSelectedSport] = useState('ALL');
  const [selectedMatch, setSelectedMatch] = useState(null);
  const [updating, setUpdating] = useState(false);
  const [commentText, setCommentText] = useState('');
  const [commentTag, setCommentTag] = useState('EVENT');
  const [editScoreA, setEditScoreA] = useState('');
  const [editScoreB, setEditScoreB] = useState('');
  const [editDetail, setEditDetail] = useState('');
  const [editStatus, setEditStatus] = useState('');

  // Filter matches by sport
  const filteredMatches = matches.filter(m => {
    if (selectedSport === 'ALL') return true;
    return m.sport_name?.toLowerCase().includes(selectedSport.toLowerCase());
  });

  // Current active match
  const currentMatch = filteredMatches.find(m => m.id === selectedMatch?.id) || filteredMatches[0] || matches[0] || null;

  const canEdit = user && ['ADMIN', 'COACH', 'ORGANIZER'].includes(user.role);

  // SPORT-SPECIFIC QUICK ACTIONS
  const handleScoreAction = async (actionType, val, teamTarget = 'A') => {
    if (!currentMatch) return;
    setUpdating(true);

    let newScoreA = currentMatch.score_team_a;
    let newScoreB = currentMatch.score_team_b;
    let newDetail = currentMatch.current_detail;
    let tag = 'SCORE';
    let comment = '';

    const sport = currentMatch.sport_name?.toLowerCase() || '';

    if (sport.includes('cricket')) {
      // Cricket format: "178/4"
      const parts = newScoreA.split('/');
      let runs = parseInt(parts[0]) || 0;
      let wkts = parts.length > 1 ? parseInt(parts[1]) || 0 : 0;

      if (actionType === 'RUN') {
        runs += val;
        newScoreA = `${runs}/${wkts}`;
        comment = `${val} run(s) scored.`;
        if (val === 4) {
          tag = 'BOUNDARY';
          comment = 'FOUR! Pierces the off-side gap beautifully to the boundary rope!';
          confetti({ particleCount: 50, spread: 70, origin: { y: 0.7 } });
        } else if (val === 6) {
          tag = 'SIX';
          comment = 'SIX! High, handsome and deep into the crowd! 95m maximum!';
          confetti({ particleCount: 85, spread: 100, origin: { y: 0.6 } });
        }
      } else if (actionType === 'WICKET') {
        wkts = Math.min(10, wkts + 1);
        newScoreA = `${runs}/${wkts}`;
        tag = 'WICKET';
        comment = 'OUT! Clean bowled / caught in the deep! Big wicket falls!';
      } else if (actionType === 'EXTRA') {
        runs += 1;
        newScoreA = `${runs}/${wkts}`;
        tag = 'EXTRA';
        comment = val === 'WIDE' ? 'Wide ball called by the umpire (+1 Extra run).' : 'No-ball! Free hit coming up!';
      }
    } else if (sport.includes('football')) {
      // Football format: "2" vs "1"
      if (teamTarget === 'A') {
        let g = parseInt(newScoreA) || 0;
        g += 1;
        newScoreA = String(g);
        tag = 'GOAL';
        comment = `GOAL! ${currentMatch.team_a_name} finds the back of the net! Sensational finish!`;
        confetti({ particleCount: 80, spread: 90, origin: { y: 0.6 } });
      } else {
        let g = parseInt(newScoreB) || 0;
        g += 1;
        newScoreB = String(g);
        tag = 'GOAL';
        comment = `GOAL! ${currentMatch.team_b_name} scores! High quality strike!`;
        confetti({ particleCount: 80, spread: 90, origin: { y: 0.6 } });
      }
    } else if (sport.includes('badminton')) {
      // Badminton format: points or sets e.g. "20 (Set 3)"
      if (teamTarget === 'A') {
        let pts = parseInt(newScoreA) || 0;
        pts += 1;
        newScoreA = `${pts} (Set 3)`;
        tag = 'SMASH';
        comment = `POINT! Sharp down-the-line smash by ${currentMatch.team_a_name}!`;
        if (pts >= 21) {
          confetti({ particleCount: 90, spread: 100, origin: { y: 0.5 } });
        }
      } else {
        let pts = parseInt(newScoreB) || 0;
        pts += 1;
        newScoreB = `${pts} (Set 3)`;
        tag = 'POINT';
        comment = `POINT! Net tumble and winner by ${currentMatch.team_b_name}!`;
      }
    } else if (sport.includes('basketball')) {
      if (teamTarget === 'A') {
        let pts = parseInt(newScoreA) || 0;
        pts += val;
        newScoreA = String(pts);
        tag = val === 3 ? 'THREE_PTR' : 'BASKET';
        comment = val === 3 ? 'THREE-POINTER! From deep behind the arc!' : `Basket! +${val} points for ${currentMatch.team_a_name}.`;
        if (val === 3) confetti({ particleCount: 60, spread: 80, origin: { y: 0.6 } });
      } else {
        let pts = parseInt(newScoreB) || 0;
        pts += val;
        newScoreB = String(pts);
        tag = 'BASKET';
        comment = `Basket! +${val} points for ${currentMatch.team_b_name}.`;
      }
    }

    try {
      await sportsAPI.updateMatchScore(currentMatch.id, {
        score_team_a: newScoreA,
        score_team_b: newScoreB,
        comment: comment,
        tag: tag,
        comment_time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      });
      onRefresh();
    } catch (err) {
      console.error(err);
    } finally {
      setUpdating(false);
    }
  };

  const handleCustomUpdate = async (e) => {
    e.preventDefault();
    if (!currentMatch) return;
    setUpdating(true);
    try {
      await sportsAPI.updateMatchScore(currentMatch.id, {
        score_team_a: editScoreA || currentMatch.score_team_a,
        score_team_b: editScoreB || currentMatch.score_team_b,
        status: editStatus || currentMatch.status,
        current_detail: editDetail || currentMatch.current_detail,
        comment: commentText || undefined,
        tag: commentTag,
        comment_time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      });
      setCommentText('');
      onRefresh();
      if (editStatus === 'COMPLETED') {
        confetti({ particleCount: 100, spread: 120, origin: { y: 0.5 } });
      }
    } catch (err) {
      console.error(err);
    } finally {
      setUpdating(false);
    }
  };

  const sportName = currentMatch?.sport_name?.toLowerCase() || '';

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Top Banner / Controls */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 14 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Radio color="#ef4444" size={26} className="animate-pulse" /> Multi-Sport Live Scoreboard & Match Center
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13 }}>
            Real-time live scoring for Cricket, Football, Badminton, Basketball & Collegiate Sports
          </p>
        </div>

        <button onClick={onRefresh} className="btn-secondary" style={{ padding: '8px 14px' }}>
          <RefreshCw size={15} /> Refresh All Scores
        </button>
      </div>

      {/* MULTIPLE GAME FILTER TABS (Requested by User!) */}
      <div style={{ display: 'flex', gap: 8, overflowX: 'auto', paddingBottom: 4 }}>
        {[
          { id: 'ALL', label: 'All Sports' },
          { id: 'Cricket', label: '🏏 Cricket' },
          { id: 'Football', label: '⚽ Football' },
          { id: 'Badminton', label: '🏸 Badminton' },
          { id: 'Basketball', label: '🏀 Basketball' },
          { id: 'Volleyball', label: '🏐 Volleyball' },
        ].map(tab => (
          <button
            key={tab.id}
            onClick={() => setSelectedSport(tab.id)}
            style={{
              padding: '8px 16px',
              borderRadius: 20,
              fontSize: 12.5,
              fontWeight: 700,
              backgroundColor: selectedSport === tab.id ? 'var(--accent-primary)' : 'var(--bg-card)',
              color: selectedSport === tab.id ? '#ffffff' : 'var(--text-secondary)',
              border: `1px solid ${selectedSport === tab.id ? 'var(--accent-primary)' : 'var(--border-color)'}`,
              boxShadow: selectedSport === tab.id ? '0 2px 8px rgba(37,99,235,0.3)' : 'none',
              whiteSpace: 'nowrap',
            }}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Matches Selector Strip */}
      <div style={{ display: 'flex', gap: 12, overflowX: 'auto', paddingBottom: 6 }}>
        {filteredMatches.map((m) => {
          const isSelected = currentMatch?.id === m.id;
          const isLive = m.status === 'LIVE';
          return (
            <div
              key={m.id}
              onClick={() => setSelectedMatch(m)}
              className="card"
              style={{
                minWidth: 240,
                cursor: 'pointer',
                padding: '14px 18px',
                borderColor: isSelected ? 'var(--accent-primary)' : isLive ? '#ef4444' : 'var(--border-color)',
                backgroundColor: isSelected ? 'var(--accent-primary-subtle)' : 'var(--bg-card)',
                transform: isSelected ? 'scale(1.02)' : 'none',
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--text-muted)' }}>
                  {m.sport_name?.toUpperCase()}
                </span>
                <span className={`badge ${isLive ? 'badge-live' : m.status === 'COMPLETED' ? 'badge-completed' : 'badge-upcoming'}`}>
                  {isLive && <span style={{ width: 6, height: 6, borderRadius: '50%', background: '#dc2626', display: 'inline-block' }}></span>}
                  {m.status}
                </span>
              </div>
              <div style={{ fontWeight: 700, fontSize: 14 }}>
                {m.team_a_name} <span style={{ color: 'var(--accent-primary)', fontWeight: 800 }}>{m.score_team_a}</span>
              </div>
              <div style={{ fontWeight: 700, fontSize: 14, color: 'var(--text-secondary)' }}>
                vs {m.team_b_name} <span style={{ color: 'var(--accent-primary)', fontWeight: 800 }}>{m.score_team_b}</span>
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 6 }}>
                📍 {m.venue?.split('-')[0]}
              </div>
            </div>
          );
        })}
      </div>

      {currentMatch && (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 340px), 1fr))', gap: 20 }}>
          {/* Main Large Score Card */}
          <div className="card score-box">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
              <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase' }}>
                🏆 {currentMatch.sport_name} • {currentMatch.tournament_title || 'Campus League Match'}
              </span>
              <span className={`badge ${currentMatch.status === 'LIVE' ? 'badge-live' : currentMatch.status === 'COMPLETED' ? 'badge-completed' : 'badge-upcoming'}`}>
                {currentMatch.status}
              </span>
            </div>

            {/* Teams & Scores Comparison */}
            <div className="scoreboard-matchup" style={{ display: 'grid', gridTemplateColumns: '1fr auto 1fr', alignItems: 'center', gap: 12, margin: '16px 0', textAlign: 'center' }}>
              <div>
                <img
                  src={currentMatch.team_a_logo || 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?auto=format&fit=crop&w=200&q=80'}
                  alt={currentMatch.team_a_name}
                  onError={(e) => handleImageFallback(e, 'team', currentMatch.team_a_name?.substring(0, 2).toUpperCase())}
                  className="scoreboard-logo"
                  style={{ width: 68, height: 68, borderRadius: '50%', objectFit: 'cover', margin: '0 auto 8px', border: '3px solid var(--accent-primary)' }}
                />
                <h3 style={{ fontSize: 16, fontWeight: 800 }}>{currentMatch.team_a_name}</h3>
                <div className="score-num" style={{ color: 'var(--accent-primary)' }}>{currentMatch.score_team_a}</div>
              </div>

              <div style={{ fontWeight: 900, color: 'var(--text-muted)', fontSize: 20 }}>VS</div>

              <div>
                <img
                  src={currentMatch.team_b_logo || 'https://images.unsplash.com/photo-1531415074868-036b107e775a?auto=format&fit=crop&w=200&q=80'}
                  alt={currentMatch.team_b_name}
                  onError={(e) => handleImageFallback(e, 'team', currentMatch.team_b_name?.substring(0, 2).toUpperCase())}
                  className="scoreboard-logo"
                  style={{ width: 68, height: 68, borderRadius: '50%', objectFit: 'cover', margin: '0 auto 8px', border: '3px solid var(--border-color)' }}
                />
                <h3 style={{ fontSize: 16, fontWeight: 800 }}>{currentMatch.team_b_name}</h3>
                <div className="score-num" style={{ color: 'var(--text-secondary)' }}>{currentMatch.score_team_b}</div>
              </div>
            </div>

            {/* Match Status Detail Banner */}
            <div style={{
              backgroundColor: 'var(--bg-card-subtle)',
              border: '1px solid var(--border-color)',
              padding: '12px 16px',
              borderRadius: 12,
              textAlign: 'center',
              fontWeight: 700,
              fontSize: 14,
              color: 'var(--accent-primary)'
            }}>
              ⚡ {currentMatch.current_detail}
            </div>

            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, color: 'var(--text-muted)', marginTop: 14 }}>
              <span>📍 {currentMatch.venue}</span>
              <span>🕒 {new Date(currentMatch.match_date).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', day: 'numeric', month: 'short' })}</span>
            </div>

            {/* SPORT-SPECIFIC LIVE CONTROLLER (Cricket, Football, Badminton, Basketball) */}
            {canEdit && (
              <div style={{ marginTop: 24, paddingTop: 18, borderTop: '1px dashed var(--border-color)' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                  <span style={{ fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Flame size={16} color="#ef4444" /> Live Scorepad ({currentMatch.sport_name} • {user.role})
                  </span>
                  <span style={{ fontSize: 11, color: 'var(--text-muted)' }}>Instant sync to database</span>
                </div>

                {/* CRICKET BUTTONS */}
                {sportName.includes('cricket') && (
                  <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 14 }}>
                    <button onClick={() => handleScoreAction('RUN', 1)} disabled={updating} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700 }}>+1 Run</button>
                    <button onClick={() => handleScoreAction('RUN', 2)} disabled={updating} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700 }}>+2 Runs</button>
                    <button onClick={() => handleScoreAction('RUN', 4)} disabled={updating} className="btn-primary" style={{ padding: '6px 14px', fontSize: 12, fontWeight: 800 }}>⚡ 4 BOUNDARY</button>
                    <button onClick={() => handleScoreAction('RUN', 6)} disabled={updating} className="btn-primary" style={{ padding: '6px 14px', fontSize: 12, fontWeight: 800, background: 'linear-gradient(135deg, #7c3aed, #4f46e5)' }}>🔥 6 MAXIMUM</button>
                    <button onClick={() => handleScoreAction('WICKET', 1)} disabled={updating} className="btn-danger" style={{ padding: '6px 14px', fontSize: 12, fontWeight: 800 }}>🔴 OUT / WICKET</button>
                    <button onClick={() => handleScoreAction('EXTRA', 'WIDE')} disabled={updating} className="btn-secondary" style={{ padding: '6px 10px', fontSize: 11 }}>Wide (+1)</button>
                  </div>
                )}

                {/* FOOTBALL BUTTONS */}
                {sportName.includes('football') && (
                  <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 14 }}>
                    <button onClick={() => handleScoreAction('GOAL', 1, 'A')} disabled={updating} className="btn-primary" style={{ padding: '8px 16px', fontSize: 12.5, fontWeight: 800 }}>
                      ⚽ +1 GOAL ({currentMatch.team_a_name})
                    </button>
                    <button onClick={() => handleScoreAction('GOAL', 1, 'B')} disabled={updating} className="btn-secondary" style={{ padding: '8px 16px', fontSize: 12.5, fontWeight: 800 }}>
                      ⚽ +1 GOAL ({currentMatch.team_b_name})
                    </button>
                  </div>
                )}

                {/* BADMINTON BUTTONS */}
                {sportName.includes('badminton') && (
                  <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 14 }}>
                    <button onClick={() => handleScoreAction('POINT', 1, 'A')} disabled={updating} className="btn-primary" style={{ padding: '8px 16px', fontSize: 12.5, fontWeight: 800 }}>
                      🏸 +1 Pt ({currentMatch.team_a_name})
                    </button>
                    <button onClick={() => handleScoreAction('POINT', 1, 'B')} disabled={updating} className="btn-secondary" style={{ padding: '8px 16px', fontSize: 12.5, fontWeight: 800 }}>
                      🏸 +1 Pt ({currentMatch.team_b_name})
                    </button>
                  </div>
                )}

                {/* BASKETBALL BUTTONS */}
                {sportName.includes('basketball') && (
                  <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 14 }}>
                    <button onClick={() => handleScoreAction('BASKET', 2, 'A')} disabled={updating} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700 }}>🏀 +2 PTS (A)</button>
                    <button onClick={() => handleScoreAction('BASKET', 3, 'A')} disabled={updating} className="btn-primary" style={{ padding: '6px 14px', fontSize: 12, fontWeight: 800 }}>🔥 +3 PTR (A)</button>
                    <button onClick={() => handleScoreAction('BASKET', 2, 'B')} disabled={updating} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700 }}>🏀 +2 PTS (B)</button>
                    <button onClick={() => handleScoreAction('BASKET', 3, 'B')} disabled={updating} className="btn-secondary" style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700 }}>🔥 +3 PTR (B)</button>
                  </div>
                )}

                {/* Edit Form */}
                <form onSubmit={handleCustomUpdate} style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>{currentMatch.team_a_name} Score</label>
                      <input
                        type="text"
                        placeholder={currentMatch.score_team_a}
                        value={editScoreA}
                        onChange={(e) => setEditScoreA(e.target.value)}
                        style={{ width: '100%' }}
                      />
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>{currentMatch.team_b_name} Score</label>
                      <input
                        type="text"
                        placeholder={currentMatch.score_team_b}
                        value={editScoreB}
                        onChange={(e) => setEditScoreB(e.target.value)}
                        style={{ width: '100%' }}
                      />
                    </div>
                  </div>

                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Match Status</label>
                      <select value={editStatus || currentMatch.status} onChange={(e) => setEditStatus(e.target.value)} style={{ width: '100%' }}>
                        <option value="SCHEDULED">Scheduled</option>
                        <option value="LIVE">Live</option>
                        <option value="COMPLETED">Completed</option>
                      </select>
                    </div>
                    <div>
                      <label style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-muted)' }}>Current Status Note</label>
                      <input
                        type="text"
                        placeholder="e.g. Inning 2 - 18.2 overs or 2nd Half 74'"
                        value={editDetail}
                        onChange={(e) => setEditDetail(e.target.value)}
                        style={{ width: '100%' }}
                      />
                    </div>
                  </div>

                  <div style={{ display: 'flex', gap: 8 }}>
                    <input
                      type="text"
                      placeholder="Add commentary update (e.g. Great smash / Goal shot!)..."
                      value={commentText}
                      onChange={(e) => setCommentText(e.target.value)}
                      style={{ flex: 1 }}
                    />
                    <select value={commentTag} onChange={(e) => setCommentTag(e.target.value)} style={{ width: 110 }}>
                      <option value="EVENT">Event</option>
                      <option value="BOUNDARY">4 Four</option>
                      <option value="SIX">6 Six</option>
                      <option value="WICKET">Wicket</option>
                      <option value="GOAL">Goal</option>
                      <option value="SMASH">Smash</option>
                    </select>
                    <button type="submit" disabled={updating} className="btn-primary" style={{ padding: '8px 14px' }}>
                      Update
                    </button>
                  </div>
                </form>
              </div>
            )}
          </div>

          {/* Live Commentary & Highlights */}
          <div className="card">
            <h3 style={{ fontSize: 16, fontWeight: 800, marginBottom: 14, display: 'flex', alignItems: 'center', gap: 8 }}>
              <Clock size={18} color="var(--accent-primary)" /> Live {currentMatch.sport_name} Commentary & Highlights
            </h3>

            {currentMatch.commentary && currentMatch.commentary.length > 0 ? (
              <div style={{ display: 'flex', flexDirection: 'column', gap: 12, maxHeight: 440, overflowY: 'auto', paddingRight: 4 }}>
                {currentMatch.commentary.map((c, idx) => {
                  const isBoundary = c.tag === 'BOUNDARY' || c.tag === 'SIX' || c.tag === 'GOAL' || c.tag === 'SMASH';
                  const isWicket = c.tag === 'WICKET';
                  return (
                    <div
                      key={idx}
                      style={{
                        padding: '10px 14px',
                        borderRadius: 10,
                        backgroundColor: isBoundary ? 'var(--accent-primary-subtle)' : isWicket ? 'var(--accent-danger-subtle)' : 'var(--bg-card-subtle)',
                        borderLeft: `4px solid ${isBoundary ? '#3b82f6' : isWicket ? '#ef4444' : 'var(--border-color)'}`,
                        fontSize: 13,
                      }}
                    >
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 4 }}>
                        <span style={{ fontWeight: 800, fontFamily: 'var(--font-mono)', fontSize: 11.5, color: 'var(--accent-primary)' }}>
                          ⏱️ {c.time}
                        </span>
                        <span style={{
                          fontSize: 10,
                          fontWeight: 700,
                          textTransform: 'uppercase',
                          color: isBoundary ? '#2563eb' : isWicket ? '#ef4444' : 'var(--text-muted)'
                        }}>
                          {c.tag || 'UPDATE'}
                        </span>
                      </div>
                      <p style={{ fontWeight: 500, color: 'var(--text-primary)' }}>{c.text}</p>
                    </div>
                  );
                })}
              </div>
            ) : (
              <div style={{ textAlign: 'center', padding: '40px 20px', color: 'var(--text-muted)' }}>
                <Clock size={36} style={{ margin: '0 auto 10px', opacity: 0.5 }} />
                <p>No commentary recorded yet. Match is scheduled to begin soon.</p>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
