import React from 'react';
import {
  ArrowLeft, User, Shield, Trophy, Award, Phone, Mail, MapPin, Star,
  HeartPulse, Activity, Zap, CheckCircle2, UserCheck, Flame, Printer,
  CalendarCheck, ExternalLink, MessageSquare, Building2
} from 'lucide-react';
import { handleImageFallback } from '../imageHelper';

export default function CandidateDetailPage({ candidate, user, onBack, onNavigateTab }) {
  if (!candidate) {
    return (
      <div style={{ textAlign: 'center', padding: '60px 20px' }}>
        <h2>No Candidate Selected</h2>
        <button onClick={onBack} className="btn-primary" style={{ marginTop: 14 }}>
          <ArrowLeft size={16} /> Return to Dashboard
        </button>
      </div>
    );
  }

  const role = (candidate.role || candidate.type || 'PLAYER').toUpperCase();
  const isPlayer = role === 'PLAYER';
  const isCoach = role === 'COACH';
  const isOrg = role === 'ORGANIZER' || role === 'ORGANIZATION';

  const sportName = (candidate.sport || candidate.sport_name || 'Cricket').toLowerCase();
  const isCricket = sportName.includes('cricket');
  const isFootball = sportName.includes('football');
  const isBadminton = sportName.includes('badminton');
  const isBasketball = sportName.includes('basketball');

  const handlePrint = () => {
    window.print();
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 20, maxWidth: 1040, margin: '0 auto', paddingBottom: 40 }}>
      {/* Top Breadcrumb & Actions Bar (Clean Old-Style Header) */}
      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        flexWrap: 'wrap',
        gap: 12,
        paddingBottom: 12,
        borderBottom: '1px solid var(--border-color)',
      }}>
        <button
          onClick={onBack}
          className="btn-secondary"
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: 8,
            fontSize: 12.5,
            fontWeight: 700,
            padding: '7px 14px',
            borderRadius: 8,
          }}
        >
          <ArrowLeft size={15} />
          <span>Back to Dashboard</span>
        </button>

        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <span style={{ fontSize: 12, color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
            Record ID: #{candidate.id || 101} • {candidate.username || 'USR-PROFILE'}
          </span>

          <button
            onClick={handlePrint}
            className="btn-secondary"
            style={{ fontSize: 12, padding: '6px 12px', gap: 6, borderRadius: 8 }}
            title="Print Candidate Record"
          >
            <Printer size={14} /> Print Dossier
          </button>
        </div>
      </div>

      {/* Main Hero Card (Clean Old Design) */}
      <div className="card" style={{ padding: '22px 24px' }}>
        <div style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 18,
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
            <img
              src={candidate.avatar || 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=200&q=80'}
              alt={candidate.name}
              onError={(e) => handleImageFallback(e, candidate.role?.toLowerCase() || 'athlete', candidate.initials || 'CD')}
              style={{
                width: 72,
                height: 72,
                borderRadius: isOrg ? 12 : '50%',
                objectFit: 'cover',
                border: '2px solid var(--accent-primary)',
              }}
            />

            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                <h1 style={{ fontSize: 22, fontWeight: 800, margin: 0, color: 'var(--text-primary)' }}>
                  {candidate.name}
                </h1>
                {candidate.jersey && (
                  <span className="badge badge-upcoming" style={{ fontSize: 11, fontWeight: 800 }}>
                    #{candidate.jersey}
                  </span>
                )}
                <span className={`badge ${isOrg ? 'badge-warning' : isCoach ? 'badge-completed' : 'badge-upcoming'}`} style={{ fontSize: 11 }}>
                  {isOrg ? '🏢 Organization' : isCoach ? '📋 Head Coach' : '🏃 Athlete'}
                </span>
              </div>

              <div style={{ fontSize: 13, color: 'var(--text-secondary)', marginTop: 4, display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
                <span>🎯 {candidate.sport || candidate.sport_name || 'Athletics & Games'}</span>
                <span>•</span>
                <span>{candidate.position || candidate.tag || 'Varsity Representative'}</span>
                <span>•</span>
                <span style={{ color: 'var(--accent-success)', fontWeight: 700 }}>
                  ✔ Verified Member
                </span>
              </div>
            </div>
          </div>

          {/* Quick Buttons */}
          <div style={{ display: 'flex', gap: 8 }}>
            <button
              onClick={() => onNavigateTab && onNavigateTab('feedback')}
              className="btn-primary"
              style={{ fontSize: 12, padding: '7px 14px', gap: 6 }}
            >
              <MessageSquare size={14} /> Send Inquiry
            </button>
            <button
              onClick={() => onNavigateTab && onNavigateTab('attendance')}
              className="btn-secondary"
              style={{ fontSize: 12, padding: '7px 14px', gap: 6 }}
            >
              <CalendarCheck size={14} /> Attendance Sheet
            </button>
          </div>
        </div>
      </div>

      {/* =========================================================================
          PLAYER: REALISTIC & LOGICAL SPORTS METRICS
         ========================================================================= */}
      {isPlayer && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* 4 Stat Metric Cards (Realistic Values Based on Exact Sport) */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: 14 }}>
            {/* 1. Matches Played */}
            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700, textTransform: 'uppercase' }}>
                Matches Played
              </div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--text-primary)', marginTop: 4 }}>
                {candidate.matchesPlayed ?? candidate.matches_played ?? 0}
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>Round-Figure Count</div>
            </div>

            {/* 2. Primary Sport Metric (Logical & Realistic from Database) */}
            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700, textTransform: 'uppercase' }}>
                {isCricket ? 'Career Runs' : isFootball ? 'Goals Scored' : isBadminton ? 'Match Wins' : isBasketball ? 'Points Scored' : 'Career Score'}
              </div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-primary)', marginTop: 4 }}>
                {candidate.runsOrGoals ?? candidate.runs_or_goals ?? 0}
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>
                {isCricket ? 'Batting Performance' :
                 isFootball ? 'Offensive Scoring' :
                 isBadminton ? 'Singles Wins' :
                 isBasketball ? 'Offensive Points' :
                 'Official Record'}
              </div>
            </div>

            {/* 3. Secondary Sport Metric (Logical & Realistic from Database) */}
            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700, textTransform: 'uppercase' }}>
                {isCricket ? 'Wickets Taken' : isFootball ? 'Assists' : isBadminton ? 'Championship Titles' : isBasketball ? 'Assists & Steals' : 'Honors'}
              </div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-success)', marginTop: 4 }}>
                {candidate.wickets_or_assists ?? 0}
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>
                {isCricket ? 'Bowling Stats' :
                 isFootball ? 'Playmaking Assists' :
                 isBadminton ? 'Tournament Titles' :
                 isBasketball ? 'Defensive Stats' :
                 'Tournament Performance'}
              </div>
            </div>

            {/* 4. Win Rate */}
            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700, textTransform: 'uppercase' }}>
                Match Win Rate
              </div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-warning)', marginTop: 4 }}>
                {candidate.win_rate || '0%'}
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>Official Match Win Ratio</div>
            </div>
          </div>

          {/* Biometrics & Physical Conditioning */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 300px), 1fr))', gap: 16 }}>
            <div className="card">
              <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 12, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Activity size={16} color="var(--accent-primary)" /> Athlete Biometrics & Team Information
              </h3>

              <div style={{ display: 'flex', flexDirection: 'column', gap: 8, fontSize: 13 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: 6, borderBottom: '1px solid var(--border-color)' }}>
                  <span style={{ color: 'var(--text-muted)' }}>Registered Team:</span>
                  <strong>{candidate.team_name || 'Gujarat State Titans'}</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: 6, borderBottom: '1px solid var(--border-color)' }}>
                  <span style={{ color: 'var(--text-muted)' }}>Specialist Position:</span>
                  <strong>{candidate.position || 'Top-Order Batsman'}</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: 6, borderBottom: '1px solid var(--border-color)' }}>
                  <span style={{ color: 'var(--text-muted)' }}>Blood Group:</span>
                  <strong>{candidate.blood_group || 'O+'}</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: 6, borderBottom: '1px solid var(--border-color)' }}>
                  <span style={{ color: 'var(--text-muted)' }}>Height:</span>
                  <strong>{candidate.height_cm || 180} cm</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: 6, borderBottom: '1px solid var(--border-color)' }}>
                  <span style={{ color: 'var(--text-muted)' }}>Weight:</span>
                  <strong>{candidate.weight_kg || 72} kg</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span style={{ color: 'var(--text-muted)' }}>Fitness Rating:</span>
                  <strong style={{ color: 'var(--accent-success)' }}>{candidate.fitness_score || 94}% Ready</strong>
                </div>
              </div>
            </div>

            {/* Test Report & Conditioning */}
            <div className="card">
              <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 12, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Flame size={16} color="var(--accent-danger)" /> Physical Test Report & Coach Remarks
              </h3>

              <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, fontWeight: 700, marginBottom: 4 }}>
                    <span>100m Sprint Timing</span>
                    <span style={{ fontFamily: 'var(--font-mono)', color: 'var(--accent-success)' }}>11.20 sec</span>
                  </div>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div style={{ width: '92%', height: '100%', background: 'var(--accent-success)', borderRadius: 3 }} />
                  </div>
                </div>

                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, fontWeight: 700, marginBottom: 4 }}>
                    <span>Yo-Yo Stamina Level</span>
                    <span style={{ fontFamily: 'var(--font-mono)', color: 'var(--accent-primary)' }}>19.2 / 21</span>
                  </div>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div style={{ width: '88%', height: '100%', background: 'var(--accent-primary)', borderRadius: 3 }} />
                  </div>
                </div>

                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, fontWeight: 700, marginBottom: 4 }}>
                    <span>Agility & Reaction Score</span>
                    <span style={{ fontFamily: 'var(--font-mono)', color: 'var(--accent-warning)' }}>94 / 100</span>
                  </div>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div style={{ width: '94%', height: '100%', background: 'var(--accent-warning)', borderRadius: 3 }} />
                  </div>
                </div>

                <div style={{
                  padding: '10px 12px',
                  backgroundColor: 'var(--bg-card-subtle)',
                  borderRadius: 8,
                  fontSize: 12,
                  color: 'var(--text-secondary)',
                  lineHeight: 1.5,
                  marginTop: 4,
                }}>
                  <strong>Coach Rahul's Evaluation:</strong> High match readiness. Fast sprint between wickets with high composure during tight run-chases.
                </div>
              </div>
            </div>
          </div>

          {/* Career Honors & Certificates */}
          <div className="card">
            <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 8, display: 'flex', alignItems: 'center', gap: 8 }}>
              <Award size={16} color="var(--accent-warning)" /> Verified Career Honors & Accolades
            </h3>
            <p style={{ margin: '0 0 12px 0', fontSize: 13, color: 'var(--text-secondary)' }}>
              {candidate.achievements || 'State Inter-College Championship 2025 Best Batsman, 846 Runs, 1 Century (104*), 6 Fifties'}
            </p>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: 10 }}>
              <div style={{ padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', background: 'var(--bg-card-subtle)', fontSize: 12 }}>
                <strong style={{ color: 'var(--accent-primary)' }}>🏆 State Inter-College Trophy Gold Medal</strong>
                <div style={{ color: 'var(--text-muted)', fontSize: 11, marginTop: 2 }}>Verified by Gujarat State Sports Directorate</div>
              </div>
              <div style={{ padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', background: 'var(--bg-card-subtle)', fontSize: 12 }}>
                <strong style={{ color: 'var(--accent-primary)' }}>🏅 Player of the Tournament Honor</strong>
                <div style={{ color: 'var(--text-muted)', fontSize: 11, marginTop: 2 }}>Zonal University Championship 2025</div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* =========================================================================
          COACH: REALISTIC RECORD & PHILOSOPHY
         ========================================================================= */}
      {isCoach && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: 14 }}>
            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>TEAMS LED</div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-primary)', marginTop: 4 }}>
                {candidate.teamsLedCount ?? candidate.teams_led_count ?? 0} Squads
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>Varsity Level</div>
            </div>

            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>CHAMPIONSHIPS WON</div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-success)', marginTop: 4 }}>
                🏆 {candidate.winnersCount ?? candidate.winners_count ?? 0} Titles
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>State Tournaments</div>
            </div>

            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>WIN RATE</div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--accent-warning)', marginTop: 4 }}>
                {candidate.winPercentage ?? candidate.win_percentage ?? 0}%
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>Official Matches</div>
            </div>

            <div className="card" style={{ padding: '16px', textAlign: 'center' }}>
              <div style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 700 }}>COACHING EXPERIENCE</div>
              <div style={{ fontSize: 26, fontWeight: 800, fontFamily: 'var(--font-mono)', color: 'var(--text-primary)', marginTop: 4 }}>
                {candidate.experienceYears ?? candidate.experience_years ?? 0} Years
              </div>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>Certified Head Coach</div>
            </div>
          </div>

          <div className="card">
            <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 8, display: 'flex', alignItems: 'center', gap: 8 }}>
              <Shield size={16} color="var(--accent-primary)" /> Tactical Specialization & Credentials
            </h3>
            <p style={{ margin: 0, fontSize: 13, color: 'var(--text-secondary)', lineHeight: 1.6 }}>
              {candidate.specialization || 'BCCI Level-2 & SAI Certified Head Coach. Specializes in pace bowling workloads, athletic speed conditioning, and tournament pressure management. Enforces strict match-based round-figure attendance.'}
            </p>
          </div>

          <div className="card">
            <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 12, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
              <span>Verified Player & Staff Testimonials</span>
              <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--accent-warning)' }}>⭐ 4.9 / 5.0 Rating</span>
            </h3>

            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              {(candidate.reviews || [
                { reviewer: 'Prof. Rajesh Mehta (Sports Director)', rating: 5, comment: 'Exceptional tactician. Led our University squad to 5 tournament championships in a row.' },
                { reviewer: 'Sahil Shankhala (Team Captain)', rating: 5, comment: 'Coach Rahul refined my batting stance and field placement instincts. Outstanding mentor.' }
              ]).map((rev, idx) => (
                <div key={idx} style={{ padding: '10px 14px', borderRadius: 8, background: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', fontSize: 12.5 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, marginBottom: 2 }}>
                    <span>{rev.reviewer || rev.author}</span>
                    <span style={{ color: '#f59e0b' }}>{'⭐'.repeat(Math.round(rev.rating || 5))}</span>
                  </div>
                  <div style={{ color: 'var(--text-secondary)', fontStyle: 'italic' }}>"{rev.comment}"</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* =========================================================================
          ORGANIZATION: REALISTIC DETAILS & POWERS
         ========================================================================= */}
      {isOrg && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          <div className="card">
            <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 12, display: 'flex', alignItems: 'center', gap: 8 }}>
              <Building2 size={16} color="var(--accent-primary)" /> Organization Governance & Board Information
            </h3>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: 12, fontSize: 13 }}>
              <div style={{ padding: '10px', background: 'var(--bg-card-subtle)', borderRadius: 8 }}>
                <span style={{ color: 'var(--text-muted)', display: 'block', fontSize: 11 }}>Headquarters:</span>
                <strong>{candidate.city || 'Ahmedabad, Gujarat'}</strong>
              </div>
              <div style={{ padding: '10px', background: 'var(--bg-card-subtle)', borderRadius: 8 }}>
                <span style={{ color: 'var(--text-muted)', display: 'block', fontSize: 11 }}>Chief Coordinator:</span>
                <strong>{candidate.coordinatorName || candidate.coordinator_name || 'Amit Sharma (Tournament Director)'}</strong>
              </div>
              <div style={{ padding: '10px', background: 'var(--bg-card-subtle)', borderRadius: 8 }}>
                <span style={{ color: 'var(--text-muted)', display: 'block', fontSize: 11 }}>Official Email:</span>
                <strong>{candidate.email || 'events@gtusports.ac.in'}</strong>
              </div>
              <div style={{ padding: '10px', background: 'var(--bg-card-subtle)', borderRadius: 8 }}>
                <span style={{ color: 'var(--text-muted)', display: 'block', fontSize: 11 }}>Phone Contact:</span>
                <strong>{candidate.phone || '+91 98999 88776'}</strong>
              </div>
              <div style={{ padding: '10px', background: 'var(--bg-card-subtle)', borderRadius: 8 }}>
                <span style={{ color: 'var(--text-muted)', display: 'block', fontSize: 11 }}>Affiliated Coach:</span>
                <strong>{candidate.selectedCoach || candidate.selected_coach_name || 'Coach Rahul Prajapati'}</strong>
              </div>
              <div style={{ padding: '10px', background: 'var(--bg-card-subtle)', borderRadius: 8 }}>
                <span style={{ color: 'var(--text-muted)', display: 'block', fontSize: 11 }}>Sanctioned Tournaments:</span>
                <strong>{candidate.activeTournaments || candidate.active_tournaments_count || 3} Active Leagues</strong>
              </div>
            </div>
          </div>

          <div className="card" style={{ background: 'var(--bg-card-subtle)' }}>
            <h3 style={{ fontSize: 15, fontWeight: 800, marginBottom: 8, display: 'flex', alignItems: 'center', gap: 8 }}>
              <CheckCircle2 size={16} color="var(--accent-success)" /> Exclusive Statutory Powers
            </h3>
            <ul style={{ margin: 0, paddingLeft: 18, fontSize: 12.5, color: 'var(--text-secondary)', lineHeight: 1.6 }}>
              <li><strong>Exclusive Ground Booking Right:</strong> Sole power to book cricket pitches, football turf, and indoor badminton complexes.</li>
              <li><strong>Coach Allocation:</strong> Power to inspect coach performance history and hire coaches for regional collegiate squads.</li>
              <li><strong>Team Registration:</strong> Power to register and charter new collegiate teams for state championships.</li>
            </ul>
          </div>
        </div>
      )}
    </div>
  );
}
