import React, { useState, useEffect } from 'react';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  Calendar, CheckCircle, Clock, AlertTriangle, UserCheck, Check, Save,
  Trophy, Activity, Target, Zap, ChevronRight, UserMinus, UserPlus, FileText,
  RefreshCw, Database, ExternalLink, Sparkles, CheckCheck, Upload
} from 'lucide-react';

export default function AttendanceView({ players, user, onRefresh }) {
  const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);
  const [scheduledMatchesCount, setScheduledMatchesCount] = useState(5);
  const [sessionFocus, setSessionFocus] = useState('Inter-College Match Day & Conditioning Drills');
  const [saving, setSaving] = useState(false);
  const [savedSuccess, setSavedSuccess] = useState(false);
  const [loadingBackend, setLoadingBackend] = useState(false);
  const [dbRecordCount, setDbRecordCount] = useState(0);
  const [lastSubmittedTime, setLastSubmittedTime] = useState(null);
  const [selectedTestReportPlayer, setSelectedTestReportPlayer] = useState(null);
  const [hasUnsavedChanges, setHasUnsavedChanges] = useState(false);

  const canMark = user && ['ADMIN', 'COACH'].includes(user?.role);
  const isPlayer = user?.role === 'PLAYER';

  // State mapping for round figure metrics per player (keyed by player id or user id)
  const [attendanceSheet, setAttendanceSheet] = useState({
    1: { matches_played: 5, drills_attended: 5, practice_matches: 2, selection: 'SELECTED', remarks: 'Captained squad, played all 5 matches.' },
    2: { matches_played: 3, drills_attended: 4, practice_matches: 2, selection: 'SELECTED', remarks: 'Rahul played 3 out of 5 scheduled matches today.' },
    3: { matches_played: 4, drills_attended: 4, practice_matches: 1, selection: 'SELECTED', remarks: 'Completed 4 badminton championship sets.' },
    4: { matches_played: 2, drills_attended: 3, practice_matches: 1, selection: 'SELECTED', remarks: 'Bowled in 2 matches, workload managed.' },
  });

  // Fetch saved attendance from backend whenever selectedDate changes
  const fetchBackendAttendance = async (dateToFetch = selectedDate) => {
    try {
      setLoadingBackend(true);
      const res = await sportsAPI.getAttendance({ date: dateToFetch });
      const data = res.data?.results || res.data || [];
      if (Array.isArray(data) && data.length > 0) {
        setDbRecordCount(data.length);
        const newSheet = { ...attendanceSheet };
        data.forEach(item => {
          const uId = item.player;
          newSheet[uId] = {
            matches_played: item.matches_played ?? 0,
            drills_attended: item.drills_attended ?? 0,
            practice_matches: item.practice_matches ?? 0,
            selection: item.selection_status || 'SELECTED',
            remarks: item.remarks || '',
          };
          if (item.matches_scheduled) {
            setScheduledMatchesCount(item.matches_scheduled);
          }
        });
        setAttendanceSheet(newSheet);
      } else {
        setDbRecordCount(0);
      }
      setHasUnsavedChanges(false);
    } catch (err) {
      console.warn('Could not fetch attendance from backend:', err);
    } finally {
      setLoadingBackend(false);
    }
  };

  useEffect(() => {
    fetchBackendAttendance(selectedDate);
  }, [selectedDate]);

  // Helper to retrieve player data
  const getPlayerData = (player) => {
    const userId = player.user_info?.id || player.user_id || player.id;
    const pDetailId = player.id;
    return attendanceSheet[userId] || attendanceSheet[pDetailId] || {
      matches_played: 3,
      drills_attended: 4,
      practice_matches: 2,
      selection: 'SELECTED',
      remarks: 'Scheduled match rotation'
    };
  };

  const updatePlayerField = (player, field, value) => {
    if (!canMark) return;
    const userId = player.user_info?.id || player.user_id || player.id;
    const pDetailId = player.id;
    const current = getPlayerData(player);
    const updated = {
      ...current,
      [field]: value
    };
    setAttendanceSheet(prev => ({
      ...prev,
      [userId]: updated,
      [pDetailId]: updated,
    }));
    setHasUnsavedChanges(true);
  };

  // Sample display list fallback
  const displayPlayers = players && players.length > 0 ? players : [
    { id: 1, user_info: { id: 1, username: 'player_sahil' }, full_name: 'Sahil Shankhala', jersey_number: 7, sport_name: 'Cricket', team_name: 'GTU Titans' },
    { id: 2, user_info: { id: 2, username: 'rahul' }, full_name: 'Rahul Kumar', jersey_number: 10, sport_name: 'Cricket', team_name: 'GTU Titans' },
    { id: 3, user_info: { id: 3, username: 'player_priya' }, full_name: 'Priya Patel', jersey_number: 1, sport_name: 'Badminton', team_name: 'Yonex Smashers' },
    { id: 4, user_info: { id: 4, username: 'player_rohit' }, full_name: 'Rohit Verma', jersey_number: 18, sport_name: 'Cricket', team_name: 'GTU Titans' },
  ];

  // If logged in as player, filter to own attendance if needed
  const filteredList = isPlayer
    ? displayPlayers.filter(p => p.user_info?.username === user?.username || p.full_name?.toLowerCase().includes(user?.full_name?.toLowerCase() || ''))
    : displayPlayers;

  const activePlayers = filteredList.length > 0 ? filteredList : displayPlayers;

  // SUBMIT ATTENDANCE AND UPDATE IN BACKEND
  const handleSubmitAttendance = async () => {
    if (!canMark) return;
    setSaving(true);
    try {
      const recordsToSave = activePlayers.map(p => {
        const pData = getPlayerData(p);
        const userId = p.user_info?.id || p.user_id || p.id;
        return {
          player_id: userId,
          matches_played: pData.matches_played,
          drills_attended: pData.drills_attended,
          practice_matches: pData.practice_matches,
          selection_status: pData.selection,
          remarks: pData.remarks || `Played ${pData.matches_played} of ${scheduledMatchesCount} matches today.`,
        };
      });

      // Execute bulk_save on backend API
      let res;
      try {
        res = await sportsAPI.bulkSaveAttendance({
          date: selectedDate,
          matches_scheduled: scheduledMatchesCount,
          session_focus: sessionFocus,
          records: recordsToSave,
        });
      } catch (e) {
        // Fallback: save one by one
        for (const rec of recordsToSave) {
          await sportsAPI.markAttendance({
            player: rec.player_id,
            coach: user?.id || null,
            date: selectedDate,
            status: rec.matches_played > 0 ? 'PRESENT' : 'ABSENT',
            session_type: 'MATCH_SIM',
            matches_scheduled: scheduledMatchesCount,
            matches_played: rec.matches_played,
            drills_attended: rec.drills_attended,
            practice_matches: rec.practice_matches,
            selection_status: rec.selection_status,
            remarks: rec.remarks,
          });
        }
      }

      setSavedSuccess(true);
      setHasUnsavedChanges(false);
      setDbRecordCount(recordsToSave.length);
      setLastSubmittedTime(new Date().toLocaleTimeString());

      // Re-fetch backend records to prove UI and database state match exactly
      await fetchBackendAttendance(selectedDate);

      if (onRefresh) onRefresh();
      setTimeout(() => setSavedSuccess(false), 8000);
    } catch (err) {
      console.error('Error submitting attendance to backend:', err);
      alert('Error updating backend database: ' + (err.message || 'Network error'));
    } finally {
      setSaving(false);
    }
  };

  // Calculate aggregates
  const totalMatchesScheduled = scheduledMatchesCount * activePlayers.length;
  const totalMatchesPlayedAggregate = activePlayers.reduce((acc, p) => acc + (getPlayerData(p).matches_played || 0), 0);
  const totalDrillsAggregate = activePlayers.reduce((acc, p) => acc + (getPlayerData(p).drills_attended || 0), 0);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 1200, margin: '0 auto', paddingBottom: 40 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
            <h2 style={{ fontSize: 24, fontWeight: 800, margin: 0, display: 'flex', alignItems: 'center', gap: 10 }}>
              <UserCheck color="var(--accent-primary)" size={28} /> Athlete Round-Figure Attendance & Match Session Sheet
            </h2>
            {dbRecordCount > 0 ? (
              <span className="badge badge-completed" style={{ fontSize: 11, fontWeight: 800 }}>
                <Database size={12} /> {dbRecordCount} Records Synced in Backend
              </span>
            ) : (
              <span className="badge badge-upcoming" style={{ fontSize: 11 }}>
                New Session Date (Not Yet Submitted)
              </span>
            )}
          </div>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13, margin: '6px 0 0 0' }}>
            {canMark
              ? 'Coach Controls: Mark match-based round-figure attendance, training drills, select/reject players, and click Submit to instantly update the backend database.'
              : 'Official athletic attendance record: Real-time matches played and training drills fetched from backend database.'}
          </p>
        </div>

        {canMark && (
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <button
              onClick={() => fetchBackendAttendance(selectedDate)}
              className="btn-secondary"
              title="Refresh from Backend"
              style={{ padding: '9px 12px' }}
            >
              <RefreshCw size={15} className={loadingBackend ? 'animate-spin' : ''} />
            </button>

            <button
              onClick={handleSubmitAttendance}
              disabled={saving}
              className="btn-primary"
              style={{
                gap: 8,
                backgroundColor: savedSuccess ? '#059669' : 'var(--accent-primary)',
                fontWeight: 800,
                padding: '10px 20px',
                borderRadius: 10,
              }}
            >
              {saving ? <RefreshCw size={16} className="animate-spin" /> : savedSuccess ? <CheckCheck size={16} /> : <Save size={16} />}
              {saving ? 'Submitting to Backend...' : savedSuccess ? 'Submitted & Updated in Backend!' : 'Submit Attendance (Save to DB)'}
            </button>
          </div>
        )}
      </div>

      {/* Unsaved Draft Changes Alert (Only updates backend AFTER clicking submit!) */}
      {hasUnsavedChanges && !savedSuccess && (
        <div style={{
          padding: '14px 18px',
          borderRadius: 14,
          backgroundColor: '#fffbeb',
          color: '#92400e',
          border: '1.5px solid #f59e0b',
          fontSize: 13,
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 12,
          boxShadow: 'var(--shadow-sm)',
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <AlertTriangle size={20} color="#d97706" />
            <div>
              <div style={{ fontWeight: 800, fontSize: 13.5 }}>
                ⚠️ Unsaved Match Attendance Changes (Draft Mode)
              </div>
              <div style={{ fontSize: 12, color: '#b45309', marginTop: 2 }}>
                Backend database has NOT been updated yet. Data will only update in backend after you click Submit.
              </div>
            </div>
          </div>

          <button
            onClick={handleSubmitAttendance}
            disabled={saving}
            className="btn-primary"
            style={{
              padding: '8px 18px',
              fontSize: 12.5,
              fontWeight: 800,
              gap: 6,
              backgroundColor: '#d97706',
              boxShadow: '0 2px 8px rgba(217, 119, 6, 0.3)',
            }}
          >
            <Upload size={14} /> Submit & Update Backend Now
          </button>
        </div>
      )}

      {/* Backend Confirmation Success Alert */}
      {savedSuccess && (
        <div style={{
          padding: '16px 20px',
          borderRadius: 14,
          backgroundColor: '#ecfdf5',
          color: '#065f46',
          border: '1.5px solid #10b981',
          fontSize: 13.5,
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 12,
          boxShadow: 'var(--shadow-md)',
          animation: 'fadeIn 0.3s ease'
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            <div style={{ width: 38, height: 38, borderRadius: '50%', backgroundColor: '#a7f3d0', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <CheckCircle size={22} color="#059669" />
            </div>
            <div>
              <div style={{ fontWeight: 800, fontSize: 14 }}>
                ✔ Attendance for {selectedDate} Submitted & Updated in Backend Database!
              </div>
              <div style={{ fontSize: 12, color: '#047857', marginTop: 3 }}>
                Committed columns in SQLite (`api_attendance`): <strong>Athlete, Matches Scheduled, Matches Played, Training Drills, Practice Matches, Selection Status, Remarks</strong> at {lastSubmittedTime || 'just now'}.
              </div>
            </div>
          </div>

          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            <a
              href={`http://127.0.0.1:8000/api/attendance/?date=${selectedDate}`}
              target="_blank"
              rel="noreferrer"
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: 6,
                backgroundColor: '#ffffff',
                color: '#065f46',
                border: '1px solid #6ee7b7',
                padding: '6px 12px',
                borderRadius: 8,
                fontWeight: 800,
                fontSize: 12,
                textDecoration: 'none'
              }}
            >
              <Database size={13} /> View REST API JSON <ExternalLink size={12} />
            </a>
            <a
              href="http://127.0.0.1:8000/admin/api/attendance/"
              target="_blank"
              rel="noreferrer"
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: 6,
                backgroundColor: '#ffffff',
                color: '#1e3a8a',
                border: '1px solid #bfdbfe',
                padding: '6px 12px',
                borderRadius: 8,
                fontWeight: 800,
                fontSize: 12,
                textDecoration: 'none'
              }}
            >
              <ExternalLink size={13} /> Open Django Admin Table
            </a>
          </div>
        </div>
      )}

      {/* Aggregate KPI Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 140px), 1fr))', gap: 12 }}>
        <div className="card" style={{ padding: '14px 18px', textAlign: 'center' }}>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>Scheduled Per Player</div>
          <div style={{ fontSize: 22, fontWeight: 900, color: 'var(--text-primary)', marginTop: 2 }}>{scheduledMatchesCount} Matches</div>
          <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 2 }}>Round figure baseline</div>
        </div>
        <div className="card" style={{ padding: '14px 18px', textAlign: 'center' }}>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>Total Matches Played</div>
          <div style={{ fontSize: 22, fontWeight: 900, color: '#10b981', marginTop: 2 }}>{totalMatchesPlayedAggregate} Matches</div>
          <div style={{ fontSize: 11, color: '#059669', marginTop: 2 }}>Across {activePlayers.length} athletes</div>
        </div>
        <div className="card" style={{ padding: '14px 18px', textAlign: 'center' }}>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>Conditioning Drills</div>
          <div style={{ fontSize: 22, fontWeight: 900, color: '#f59e0b', marginTop: 2 }}>{totalDrillsAggregate} Drills</div>
          <div style={{ fontSize: 11, color: '#d97706', marginTop: 2 }}>Training completions</div>
        </div>
        <div className="card" style={{ padding: '14px 18px', textAlign: 'center' }}>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>Selection Status</div>
          <div style={{ fontSize: 22, fontWeight: 900, color: '#2563eb', marginTop: 2 }}>
            {activePlayers.filter(p => getPlayerData(p).selection === 'SELECTED').length} Selected
          </div>
          <div style={{ fontSize: 11, color: '#1d4ed8', marginTop: 2 }}>Squad active list</div>
        </div>
      </div>

      {/* Sheet Session Controls */}
      {canMark && (
        <div className="card" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 200px), 1fr))', gap: 14 }}>
          <div>
            <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)' }}>Session Date</label>
            <input
              type="date"
              value={selectedDate}
              onChange={(e) => setSelectedDate(e.target.value)}
              style={{ width: '100%', marginTop: 4 }}
            />
          </div>

          <div>
            <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)' }}>
              Total Matches Scheduled Today (Round Figure)
            </label>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginTop: 4 }}>
              <input
                type="number"
                min="1"
                max="10"
                value={scheduledMatchesCount}
                onChange={(e) => {
                  setScheduledMatchesCount(Math.max(1, parseInt(e.target.value) || 1));
                  setHasUnsavedChanges(true);
                }}
                style={{ width: '100%', fontWeight: 800 }}
              />
              <span style={{ fontSize: 12, color: 'var(--text-muted)', whiteSpace: 'nowrap' }}>Matches Total</span>
            </div>
          </div>

          <div>
            <label style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)' }}>Session Match Focus</label>
            <input
              type="text"
              value={sessionFocus}
              onChange={(e) => setSessionFocus(e.target.value)}
              style={{ width: '100%', marginTop: 4 }}
            />
          </div>
        </div>
      )}

      {/* Unified Multi-Viewpoint Attendance Sheet Table */}
      <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
        <div style={{ padding: '16px 20px', borderBottom: '1px solid var(--border-color)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10 }}>
          <div>
            <h3 style={{ fontSize: 16, fontWeight: 800, margin: 0, color: 'var(--text-primary)' }}>
              Unified Attendance Sheet: Matches Played & Training Drills
            </h3>
            <p style={{ margin: '2px 0 0 0', fontSize: 12, color: 'var(--text-muted)' }}>
              Round figure attendance calculation: Player attendance equals the exact number of matches played. Click "Submit Attendance" to persist to database.
            </p>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <span style={{ fontSize: 12, fontWeight: 800, color: '#1d4ed8', backgroundColor: '#eff6ff', padding: '4px 12px', borderRadius: 20, border: '1px solid #bfdbfe' }}>
              📅 {selectedDate} • {sessionFocus}
            </span>
          </div>
        </div>

        <div className="table-responsive" style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13 }}>
            <thead>
              <tr style={{ backgroundColor: 'var(--bg-card-subtle)', borderBottom: '1.5px solid var(--border-color)', color: 'var(--text-muted)', fontSize: 11.5, textTransform: 'uppercase' }}>
                <th style={{ padding: '12px 16px' }}>Athlete Details</th>
                <th style={{ padding: '12px 16px', textAlign: 'center' }}>Scheduled Matches</th>
                <th style={{ padding: '12px 16px', textAlign: 'center' }}>
                  🎯 Matches Played<br /><span style={{ fontSize: 10, textTransform: 'none', color: '#10b981' }}>(Round Figure Attendance)</span>
                </th>
                <th style={{ padding: '12px 16px', textAlign: 'center' }}>Training Drills</th>
                <th style={{ padding: '12px 16px', textAlign: 'center' }}>Practice Matches</th>
                <th style={{ padding: '12px 16px', textAlign: 'center' }}>Squad Selection</th>
                <th style={{ padding: '12px 16px', textAlign: 'center' }}>Test Report & Remarks</th>
              </tr>
            </thead>
            <tbody>
              {activePlayers.map((p) => {
                const pData = getPlayerData(p);
                const isSelected = pData.selection === 'SELECTED';
                const playedCount = pData.matches_played;
                const playerName = p.full_name || p.user_info?.username || 'Athlete';

                return (
                  <tr key={p.id} style={{ borderBottom: '1px solid var(--border-color)', transition: 'background 0.15s ease' }}>
                    {/* Athlete Details */}
                    <td style={{ padding: '14px 16px' }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                        <div style={{ width: 38, height: 38, borderRadius: '50%', backgroundColor: '#eff6ff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 800, color: '#2563eb', border: '1.5px solid #bfdbfe' }}>
                          {playerName.substring(0, 2).toUpperCase()}
                        </div>
                        <div>
                          <div style={{ fontWeight: 800, color: 'var(--text-primary)', fontSize: 14 }}>
                            {playerName} {p.jersey_number && <span style={{ fontSize: 11, color: '#dc2626', fontWeight: 800 }}>#{p.jersey_number}</span>}
                          </div>
                          <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>
                            {p.sport_name || 'Cricket'} • {p.team_name || 'University Squad'}
                          </div>
                        </div>
                      </div>
                    </td>

                    {/* Scheduled Matches */}
                    <td style={{ padding: '14px 16px', textAlign: 'center', fontWeight: 800, fontSize: 15, color: 'var(--text-muted)' }}>
                      {scheduledMatchesCount}
                    </td>

                    {/* Matches Played (Round Figure Attendance!) */}
                    <td style={{ padding: '14px 16px', textAlign: 'center' }}>
                      {canMark ? (
                        <div style={{ display: 'inline-flex', flexDirection: 'column', alignItems: 'center', gap: 6 }}>
                          <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                            <button
                              onClick={() => updatePlayerField(p, 'matches_played', Math.max(0, playedCount - 1))}
                              style={{ width: 28, height: 28, borderRadius: 6, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', fontWeight: 800, cursor: 'pointer' }}
                            >
                              -
                            </button>
                            <span style={{ fontSize: 17, fontWeight: 900, minWidth: 32, textAlign: 'center', color: playedCount > 0 ? '#10b981' : '#ef4444' }}>
                              {playedCount}
                            </span>
                            <button
                              onClick={() => updatePlayerField(p, 'matches_played', Math.min(scheduledMatchesCount, playedCount + 1))}
                              style={{ width: 28, height: 28, borderRadius: 6, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', fontWeight: 800, cursor: 'pointer' }}
                            >
                              +
                            </button>
                          </div>
                          <div style={{ fontSize: 11, fontWeight: 700, color: playedCount >= 3 ? '#059669' : playedCount > 0 ? '#d97706' : '#dc2626' }}>
                            {playedCount === scheduledMatchesCount ? '🌟 All Matches Played' : playedCount > 0 ? `Attended ${playedCount} of ${scheduledMatchesCount}` : '❌ Absent'}
                          </div>
                        </div>
                      ) : (
                        <div>
                          <div style={{ fontSize: 18, fontWeight: 900, color: '#10b981' }}>{playedCount} Matches</div>
                          <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>out of {scheduledMatchesCount} scheduled</div>
                        </div>
                      )}
                    </td>

                    {/* Drills Completed */}
                    <td style={{ padding: '14px 16px', textAlign: 'center' }}>
                      {canMark ? (
                        <div style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                          <button
                            onClick={() => updatePlayerField(p, 'drills_attended', Math.max(0, (pData.drills_attended || 0) - 1))}
                            style={{ width: 24, height: 24, borderRadius: 4, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', cursor: 'pointer' }}
                          >-</button>
                          <span style={{ fontWeight: 800, minWidth: 24 }}>{pData.drills_attended || 0}</span>
                          <button
                            onClick={() => updatePlayerField(p, 'drills_attended', (pData.drills_attended || 0) + 1)}
                            style={{ width: 24, height: 24, borderRadius: 4, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', cursor: 'pointer' }}
                          >+</button>
                        </div>
                      ) : (
                        <span style={{ fontWeight: 800 }}>{pData.drills_attended || 0} Drills</span>
                      )}
                    </td>

                    {/* Practice Matches */}
                    <td style={{ padding: '14px 16px', textAlign: 'center' }}>
                      {canMark ? (
                        <div style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                          <button
                            onClick={() => updatePlayerField(p, 'practice_matches', Math.max(0, (pData.practice_matches || 0) - 1))}
                            style={{ width: 24, height: 24, borderRadius: 4, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', cursor: 'pointer' }}
                          >-</button>
                          <span style={{ fontWeight: 800, minWidth: 24 }}>{pData.practice_matches || 0}</span>
                          <button
                            onClick={() => updatePlayerField(p, 'practice_matches', (pData.practice_matches || 0) + 1)}
                            style={{ width: 24, height: 24, borderRadius: 4, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', cursor: 'pointer' }}
                          >+</button>
                        </div>
                      ) : (
                        <span style={{ fontWeight: 800 }}>{pData.practice_matches || 0} Practice</span>
                      )}
                    </td>

                    {/* Selection Status (Coach Selects / Rejects!) */}
                    <td style={{ padding: '14px 16px', textAlign: 'center' }}>
                      {canMark ? (
                        <button
                          onClick={() => updatePlayerField(p, 'selection', isSelected ? 'REJECTED' : 'SELECTED')}
                          style={{
                            padding: '6px 12px',
                            borderRadius: 20,
                            fontSize: 11.5,
                            fontWeight: 800,
                            border: 'none',
                            cursor: 'pointer',
                            backgroundColor: isSelected ? '#dcfce7' : '#fee2e2',
                            color: isSelected ? '#15803d' : '#b91c1c',
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: 4,
                          }}
                        >
                          {isSelected ? <Check size={13} /> : <UserMinus size={13} />}
                          {isSelected ? 'Selected in Squad' : 'Benched / Rejected'}
                        </button>
                      ) : (
                        <span style={{ fontSize: 12, fontWeight: 800, color: isSelected ? '#15803d' : '#b91c1c' }}>
                          {isSelected ? '✅ Selected in Squad' : '⏸️ Bench'}
                        </span>
                      )}
                    </td>

                    {/* Test Report & Remarks */}
                    <td style={{ padding: '14px 16px', textAlign: 'center' }}>
                      <div style={{ display: 'flex', flexDirection: 'column', gap: 6, alignItems: 'center' }}>
                        <button
                          onClick={() => setSelectedTestReportPlayer({ ...p, ...pData, name: playerName })}
                          style={{
                            padding: '4px 10px',
                            borderRadius: 8,
                            fontSize: 11,
                            fontWeight: 700,
                            backgroundColor: 'var(--bg-card-subtle)',
                            border: '1px solid var(--border-color)',
                            color: 'var(--accent-primary)',
                            cursor: 'pointer',
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: 4,
                          }}
                        >
                          <FileText size={13} /> Test Report
                        </button>
                        {canMark ? (
                          <input
                            type="text"
                            value={pData.remarks || ''}
                            onChange={(e) => updatePlayerField(p, 'remarks', e.target.value)}
                            placeholder="Coach remark..."
                            style={{
                              fontSize: 11,
                              padding: '3px 6px',
                              maxWidth: 160,
                              borderRadius: 4,
                              border: '1px solid var(--border-color)'
                            }}
                          />
                        ) : (
                          <span style={{ fontSize: 11, color: 'var(--text-muted)', fontStyle: 'italic', maxWidth: 180, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                            {pData.remarks}
                          </span>
                        )}
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        {/* Dedicated Submit Action Bar at the Bottom of the Match Attendance Table Sheet */}
        <div style={{
          padding: '16px 20px',
          borderTop: '1px solid var(--border-color)',
          backgroundColor: 'var(--bg-card-subtle)',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 14,
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            <div style={{
              width: 36,
              height: 36,
              borderRadius: 8,
              backgroundColor: 'var(--bg-card)',
              border: '1px solid var(--border-color)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              color: 'var(--accent-primary)',
            }}>
              <Database size={18} />
            </div>
            <div>
              <div style={{ fontSize: 13.5, fontWeight: 800, color: 'var(--text-primary)' }}>
                Match Attendance Sheet — {selectedDate}
              </div>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>
                {activePlayers.length} athletes • {scheduledMatchesCount} matches scheduled per player • Click submit to upload and update database
              </div>
            </div>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            {savedSuccess && (
              <span style={{ fontSize: 12.5, fontWeight: 800, color: '#059669', display: 'flex', alignItems: 'center', gap: 6 }}>
                <CheckCheck size={16} /> Backend Database Updated!
              </span>
            )}

            <button
              onClick={handleSubmitAttendance}
              disabled={saving}
              className="btn-primary"
              style={{
                gap: 8,
                backgroundColor: savedSuccess ? '#059669' : 'var(--accent-primary)',
                fontWeight: 900,
                fontSize: 13.5,
                padding: '11px 24px',
                borderRadius: 10,
                boxShadow: '0 4px 14px rgba(37, 99, 235, 0.25)',
                cursor: saving ? 'not-allowed' : 'pointer',
              }}
            >
              {saving ? <RefreshCw size={17} className="animate-spin" /> : savedSuccess ? <CheckCheck size={17} /> : <Upload size={17} />}
              {saving ? 'Uploading & Updating Backend...' : savedSuccess ? 'Uploaded & Updated in Backend!' : 'Submit Match Attendance (Upload to Backend)'}
            </button>
          </div>
        </div>
      </div>

      {/* Quick Player Test Report Inspection Modal */}
      {selectedTestReportPlayer && (
        <div className="modal-overlay" onClick={() => setSelectedTestReportPlayer(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 480 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Activity size={20} color="var(--accent-primary)" />
                Fitness & Test Evaluation: {selectedTestReportPlayer.name}
              </h3>
              <button onClick={() => setSelectedTestReportPlayer(null)}><Check size={20} /></button>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10, marginBottom: 14 }}>
              <div style={{ padding: 12, borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>Fitness Index</div>
                <div style={{ fontSize: 20, fontWeight: 900, color: '#10b981' }}>94%</div>
              </div>
              <div style={{ padding: 12, borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>100m Sprint Speed</div>
                <div style={{ fontSize: 20, fontWeight: 900, color: 'var(--accent-primary)' }}>11.35s</div>
              </div>
              <div style={{ padding: 12, borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>Yo-Yo Stamina Level</div>
                <div style={{ fontSize: 20, fontWeight: 900, color: '#f59e0b' }}>Level 18.6</div>
              </div>
              <div style={{ padding: 12, borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>Technical Score</div>
                <div style={{ fontSize: 20, fontWeight: 900, color: '#8b5cf6' }}>92 / 100</div>
              </div>
            </div>

            <div style={{ padding: '12px 14px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', fontSize: 12, lineHeight: 1.5, color: 'var(--text-secondary)', marginBottom: 16 }}>
              <strong>Coach's Benchmark Verdict:</strong><br />
              "{selectedTestReportPlayer.name} has demonstrated excellent stamina, completing {getPlayerData(selectedTestReportPlayer).matches_played} matches today. Recommended for tournament starting XI."
            </div>

            <button onClick={() => setSelectedTestReportPlayer(null)} className="btn-primary" style={{ width: '100%', justifyContent: 'center' }}>
              Close Test Card
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
