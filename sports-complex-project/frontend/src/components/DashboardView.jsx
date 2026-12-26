import React from 'react';
import {
  Trophy, Radio, Users, Calendar, Shield, Package,
  ArrowRight, Flame, CheckCircle, Bell, Clock
} from 'lucide-react';

export default function DashboardView({ stats, matches, tournaments, user, setActiveTab }) {
  const liveMatch = matches.find(m => m.status === 'LIVE');

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Welcome Banner */}
      <div style={{
        background: 'linear-gradient(135deg, #1e3a8a, #3b82f6)',
        borderRadius: 20,
        padding: '28px 32px',
        color: '#ffffff',
        position: 'relative',
        overflow: 'hidden',
        boxShadow: 'var(--shadow-md)',
      }}>
        <div style={{ position: 'relative', zIndex: 2, maxWidth: 750 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 8 }}>
            <span style={{
              background: 'rgba(255, 255, 255, 0.2)',
              padding: '4px 12px',
              borderRadius: 20,
              fontSize: 12,
              fontWeight: 700,
              letterSpacing: '0.04em'
            }}>
              ROLE: {user?.role || 'GUEST ATHLETE'}
            </span>
            <span style={{ fontSize: 13, opacity: 0.9 }}>
              Unified Athletic Operations & Sports Complex Portal
            </span>
          </div>

          <h2 style={{ fontSize: 28, fontWeight: 900, marginBottom: 10, letterSpacing: '-0.02em' }}>
            Welcome back, {user?.full_name || 'Sports Champion'}!
          </h2>
          <p style={{ fontSize: 14, opacity: 0.9, lineHeight: 1.6, marginBottom: 20 }}>
            Track live college scoreboards, oversee athlete training metrics, schedule matches,
            book sports grounds, and manage sports equipment all from one unified portal.
          </p>

          <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
            <button onClick={() => setActiveTab('scores')} style={{
              backgroundColor: '#ffffff',
              color: '#1e3a8a',
              padding: '10px 20px',
              borderRadius: 10,
              fontWeight: 800,
              fontSize: 13.5,
              display: 'inline-flex',
              alignItems: 'center',
              gap: 8,
              boxShadow: '0 4px 12px rgba(0,0,0,0.15)'
            }}>
              <Radio size={16} color="#dc2626" /> View Live Scoreboard
            </button>
            <button onClick={() => setActiveTab('players')} style={{
              backgroundColor: 'rgba(255,255,255,0.15)',
              color: '#ffffff',
              border: '1px solid rgba(255,255,255,0.3)',
              padding: '10px 20px',
              borderRadius: 10,
              fontWeight: 700,
              fontSize: 13.5,
              display: 'inline-flex',
              alignItems: 'center',
              gap: 8,
            }}>
              <Users size={16} /> Player Profiles
            </button>
          </div>
        </div>
      </div>

      {/* Live Match Alert Spotlight Banner */}
      {liveMatch && (
        <div onClick={() => setActiveTab('scores')} style={{
          background: 'linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(220, 38, 38, 0.05))',
          border: '2px solid #ef4444',
          borderRadius: 16,
          padding: '16px 20px',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 16,
          cursor: 'pointer',
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
            <div style={{
              width: 44,
              height: 44,
              borderRadius: '50%',
              backgroundColor: '#fee2e2',
              color: '#dc2626',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontWeight: 900
            }}>
              <Flame size={24} className="animate-pulse" />
            </div>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <span className="badge badge-live">MATCH IS LIVE</span>
                <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)' }}>{liveMatch.sport_name}</span>
              </div>
              <div style={{ fontSize: 16, fontWeight: 800, marginTop: 4 }}>
                {liveMatch.team_a_name} ({liveMatch.score_team_a}) vs {liveMatch.team_b_name} ({liveMatch.score_team_b})
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
                ⚡ {liveMatch.current_detail}
              </div>
            </div>
          </div>

          <button className="btn-primary" style={{ background: '#dc2626', gap: 6 }}>
            Open Live Scorepad <ArrowRight size={16} />
          </button>
        </div>
      )}

      {/* Key Metric Cards Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 160px), 1fr))', gap: 14 }}>
        <div className="card" onClick={() => setActiveTab('players')} style={{ cursor: 'pointer' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: 'var(--accent-primary)', marginBottom: 8 }}>
            <Users size={22} />
            <span style={{ fontSize: 12, fontWeight: 700 }}>Athletes</span>
          </div>
          <div style={{ fontSize: 28, fontWeight: 900, fontFamily: 'var(--font-mono)' }}>{stats?.total_players || 0}</div>
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>Registered Players</div>
        </div>

        <div className="card" onClick={() => setActiveTab('scores')} style={{ cursor: 'pointer' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: '#ef4444', marginBottom: 8 }}>
            <Radio size={22} />
            <span style={{ fontSize: 12, fontWeight: 700 }}>Matches</span>
          </div>
          <div style={{ fontSize: 28, fontWeight: 900, fontFamily: 'var(--font-mono)', color: '#ef4444' }}>{stats?.live_matches || 0}</div>
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>Currently Live in Complex</div>
        </div>

        <div className="card" onClick={() => setActiveTab('tournaments')} style={{ cursor: 'pointer' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: '#f59e0b', marginBottom: 8 }}>
            <Trophy size={22} />
            <span style={{ fontSize: 12, fontWeight: 700 }}>Leagues</span>
          </div>
          <div style={{ fontSize: 28, fontWeight: 900, fontFamily: 'var(--font-mono)' }}>{stats?.active_tournaments || 0}</div>
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>Active Tournaments</div>
        </div>

        <div className="card" onClick={() => setActiveTab('teams')} style={{ cursor: 'pointer' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: '#10b981', marginBottom: 8 }}>
            <Shield size={22} />
            <span style={{ fontSize: 12, fontWeight: 700 }}>Clubs</span>
          </div>
          <div style={{ fontSize: 28, fontWeight: 900, fontFamily: 'var(--font-mono)' }}>{stats?.total_teams || 0}</div>
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>Affiliated Teams</div>
        </div>

        <div className="card" onClick={() => setActiveTab('equipment')} style={{ cursor: 'pointer' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: '#8b5cf6', marginBottom: 8 }}>
            <Package size={22} />
            <span style={{ fontSize: 12, fontWeight: 700 }}>Gear</span>
          </div>
          <div style={{ fontSize: 28, fontWeight: 900, fontFamily: 'var(--font-mono)' }}>{stats?.total_equipment || 0}</div>
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>Equipment Categories</div>
        </div>

        <div className="card" onClick={() => setActiveTab('bookings')} style={{ cursor: 'pointer' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: '#06b6d4', marginBottom: 8 }}>
            <Calendar size={22} />
            <span style={{ fontSize: 12, fontWeight: 700 }}>Grounds</span>
          </div>
          <div style={{ fontSize: 28, fontWeight: 900, fontFamily: 'var(--font-mono)' }}>{stats?.pending_bookings || 0}</div>
          <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>Pending Bookings</div>
        </div>
      </div>

      {/* Two Column Section: Recent Matches + Tournaments */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 340px), 1fr))', gap: 20 }}>
        {/* Match Fixtures Overview */}
        <div className="card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
            <h3 style={{ fontSize: 16, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
              <Clock size={18} color="var(--accent-primary)" /> Upcoming & Live Fixtures
            </h3>
            <button onClick={() => setActiveTab('scores')} style={{ fontSize: 12, fontWeight: 700, color: 'var(--accent-primary)' }}>
              All Matches →
            </button>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            {matches.slice(0, 3).map((m) => (
              <div
                key={m.id}
                onClick={() => setActiveTab('scores')}
                style={{
                  padding: '12px 14px',
                  borderRadius: 12,
                  backgroundColor: 'var(--bg-card-subtle)',
                  cursor: 'pointer',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                }}
              >
                <div>
                  <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--text-muted)' }}>{m.sport_name} • {m.venue.split('-')[0]}</div>
                  <div style={{ fontSize: 14, fontWeight: 700, marginTop: 2 }}>
                    {m.team_a_name} vs {m.team_b_name}
                  </div>
                  <div style={{ fontSize: 12, color: 'var(--accent-primary)', fontWeight: 600 }}>
                    {m.score_team_a} - {m.score_team_b}
                  </div>
                </div>
                <span className={`badge ${m.status === 'LIVE' ? 'badge-live' : m.status === 'COMPLETED' ? 'badge-completed' : 'badge-upcoming'}`}>
                  {m.status}
                </span>
              </div>
            ))}
          </div>
        </div>

        {/* Active Tournaments Overview */}
        <div className="card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
            <h3 style={{ fontSize: 16, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
              <Trophy size={18} color="var(--accent-warning)" /> Campus Tournaments
            </h3>
            <button onClick={() => setActiveTab('tournaments')} style={{ fontSize: 12, fontWeight: 700, color: 'var(--accent-primary)' }}>
              All Tournaments →
            </button>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            {tournaments.slice(0, 3).map((t) => (
              <div
                key={t.id}
                onClick={() => setActiveTab('tournaments')}
                style={{
                  padding: '12px 14px',
                  borderRadius: 12,
                  backgroundColor: 'var(--bg-card-subtle)',
                  cursor: 'pointer',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                }}
              >
                <div>
                  <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--text-muted)' }}>{t.sport_name}</div>
                  <div style={{ fontSize: 14, fontWeight: 700, marginTop: 2 }}>{t.title}</div>
                  <div style={{ fontSize: 12, color: 'var(--accent-warning)', fontWeight: 700 }}>
                    🎁 {t.prize_pool}
                  </div>
                </div>
                <span className={`badge ${t.status === 'ONGOING' ? 'badge-live' : t.status === 'COMPLETED' ? 'badge-completed' : 'badge-upcoming'}`}>
                  {t.status}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

