import React from 'react';
import {
  X, User, Shield, Trophy, Award, Phone, Mail, MapPin, Star,
  HeartPulse, Activity, Zap, CheckCircle2, UserCheck, Flame
} from 'lucide-react';
import { handleImageFallback } from '../imageHelper';

export default function SearchDetailModal({ item, onClose, onSwitchRole, currentUsername }) {
  if (!item) return null;

  const isPlayer = item.role === 'PLAYER';
  const isCoach = item.role === 'COACH';
  const isOrg = item.role === 'ORGANIZER' || item.role === 'ORGANIZATION';

  const sportLower = (item.sport || '').toLowerCase();
  const getPrimaryStatLabel = () => {
    if (sportLower.includes('cricket')) return 'Runs Scored';
    if (sportLower.includes('foot') || sportLower.includes('soccer')) return 'Goals Scored';
    if (sportLower.includes('badminton') || sportLower.includes('tennis')) return 'Match Wins';
    if (sportLower.includes('basket')) return 'Total Points';
    return 'Primary Metric';
  };
  const getSecondaryStatLabel = () => {
    if (sportLower.includes('cricket')) return 'Wickets Taken';
    if (sportLower.includes('foot') || sportLower.includes('soccer')) return 'Key Assists';
    if (sportLower.includes('badminton') || sportLower.includes('tennis')) return 'Tournament Titles';
    if (sportLower.includes('basket')) return 'Total Rebounds';
    return 'Secondary Metric';
  };

  return (
    <div className="modal-overlay" onClick={onClose} style={{ zIndex: 1200 }}>
      <div
        className="modal-content"
        onClick={(e) => e.stopPropagation()}
        style={{
          maxWidth: 620,
          width: '95%',
          maxHeight: '90vh',
          overflowY: 'auto',
          padding: '24px 22px',
          borderRadius: 20,
        }}
      >
        {/* Modal Header */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 20 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
            <img
              src={item.avatar || 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=150'}
              alt={item.name}
              onError={(e) => handleImageFallback(e, 'avatar', item.initials || 'SP')}
              style={{
                width: 64,
                height: 64,
                borderRadius: '50%',
                objectFit: 'cover',
                border: '3px solid var(--accent-primary)',
                boxShadow: 'var(--shadow-md)',
              }}
            />
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                <h3 style={{ fontSize: 20, fontWeight: 900, margin: 0, color: 'var(--text-primary)' }}>
                  {item.name}
                </h3>
                <span
                  style={{
                    fontSize: 11,
                    fontWeight: 800,
                    padding: '2px 8px',
                    borderRadius: 12,
                    backgroundColor: isPlayer ? '#dbeafe' : isCoach ? '#fef3c7' : '#dcfce7',
                    color: isPlayer ? '#1d4ed8' : isCoach ? '#b45309' : '#15803d',
                    textTransform: 'uppercase',
                  }}
                >
                  {isPlayer ? '🏃 Athlete / Player' : isCoach ? '📋 Head Coach' : '🏢 Organization'}
                </span>
                {item.jersey && (
                  <span style={{ fontSize: 11, fontWeight: 800, padding: '2px 8px', borderRadius: 12, backgroundColor: '#fee2e2', color: '#b91c1c' }}>
                    #{item.jersey}
                  </span>
                )}
              </div>
              <p style={{ margin: '4px 0 0 0', fontSize: 13, color: 'var(--text-secondary)' }}>
                {item.tag || item.sport || 'Sports Complex Associate'}
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            style={{
              padding: 6,
              borderRadius: '50%',
              backgroundColor: 'var(--bg-card-subtle)',
              border: '1px solid var(--border-color)',
              color: 'var(--text-muted)',
              cursor: 'pointer',
            }}
          >
            <X size={18} />
          </button>
        </div>

        {/* =========================================================================
            PLAYER DETAIL VIEW
           ========================================================================= */}
        {isPlayer && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {/* Quick Metrics Grid */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(120px, 1fr))', gap: 10 }}>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>Matches Played</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: 'var(--accent-primary)', marginTop: 2 }}>{item.matches_played || 12}</div>
              </div>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>{getPrimaryStatLabel()}</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: '#10b981', marginTop: 2 }}>{item.runs_or_goals || 45}</div>
              </div>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>{getSecondaryStatLabel()}</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: '#f59e0b', marginTop: 2 }}>{item.wickets_or_assists || 8}</div>
              </div>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>Fitness Score</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: '#8b5cf6', marginTop: 2 }}>{item.fitness_score || 94}%</div>
              </div>
            </div>

            {/* Profile Attributes List */}
            <div style={{ borderRadius: 14, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card)', padding: '14px 16px' }}>
              <div style={{ fontSize: 12, fontWeight: 800, color: 'var(--text-primary)', marginBottom: 10, display: 'flex', alignItems: 'center', gap: 6 }}>
                <Activity size={15} color="var(--accent-primary)" /> Athletic Profile & Biometrics
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10, fontSize: 12.5 }}>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Team:</span> <strong>{item.team_name || 'GTU Titans'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Primary Sport:</span> <strong>{item.sport || 'Cricket'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Position / Role:</span> <strong>{item.position || 'All-Rounder'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Blood Group:</span> <strong>{item.blood_group || 'O+'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Height:</span> <strong>{item.height_cm || 178} cm</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Weight:</span> <strong>{item.weight_kg || 70} kg</strong></div>
              </div>
            </div>

            {/* Achievements Card */}
            <div style={{ borderRadius: 14, border: '1px solid #bfdbfe', backgroundColor: '#eff6ff', padding: '12px 16px' }}>
              <div style={{ fontSize: 12, fontWeight: 800, color: '#1d4ed8', marginBottom: 4, display: 'flex', alignItems: 'center', gap: 6 }}>
                <Trophy size={15} color="#2563eb" /> Career Achievements & Milestones
              </div>
              <p style={{ margin: 0, fontSize: 12.5, color: '#1e3a8a', lineHeight: 1.5 }}>
                {item.achievements || 'State Inter-College Tournament MVP 2025, 4 Half-Centuries, 1 Hat-trick.'}
              </p>
            </div>
          </div>
        )}

        {/* =========================================================================
            COACH DETAIL VIEW
           ========================================================================= */}
        {isCoach && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {/* Coach History High-Level Stats */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(130px, 1fr))', gap: 10 }}>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>Teams Led</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: 'var(--accent-primary)', marginTop: 2 }}>{item.teams_led_count || 6} Squads</div>
              </div>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>Championships Won</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: '#10b981', marginTop: 2 }}>🏆 {item.winners_count || 5} Titles</div>
              </div>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>Win Rate</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: '#f59e0b', marginTop: 2 }}>{item.win_percentage || 83.3}%</div>
              </div>
              <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                <div style={{ fontSize: 11, color: 'var(--text-muted)', fontWeight: 700 }}>Experience</div>
                <div style={{ fontSize: 18, fontWeight: 900, color: '#8b5cf6', marginTop: 2 }}>{item.experience_years || 8} Years</div>
              </div>
            </div>

            {/* Specialization & Bio */}
            <div style={{ borderRadius: 14, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card)', padding: '14px 16px' }}>
              <div style={{ fontSize: 12, fontWeight: 800, color: 'var(--text-primary)', marginBottom: 6, display: 'flex', alignItems: 'center', gap: 6 }}>
                <Shield size={15} color="var(--accent-primary)" /> Tactical Specialization & Credentials
              </div>
              <p style={{ margin: 0, fontSize: 12.5, color: 'var(--text-secondary)', lineHeight: 1.5 }}>
                {item.specialization || item.bio || 'BCCI Level-2 Certified Coach. Specializes in pace bowling workloads, fitness conditioning, and high-pressure tournament match strategies.'}
              </p>
            </div>

            {/* Coach Reviews & Ratings */}
            <div style={{ borderRadius: 14, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card-subtle)', padding: '14px 16px' }}>
              <div style={{ fontSize: 12, fontWeight: 800, color: 'var(--text-primary)', marginBottom: 10, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                  <Star size={15} color="#f59e0b" fill="#f59e0b" /> Athlete & Management Reviews
                </span>
                <span style={{ fontSize: 12, fontWeight: 800, color: '#d97706' }}>⭐ 4.9 / 5.0 Rating</span>
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
                {(item.reviews || [
                  { author: 'Prof. Rajesh Mehta (Sports Director)', comment: 'Exceptional tactician. Led our University squad to 5 consecutive championships.', date: 'Aug 2026' },
                  { author: 'Sahil Shankhala (Team Captain)', comment: 'Coach Rahul refined my batting stance and game reading. Outstanding mentor!', date: 'Sep 2026' },
                ]).map((rev, idx) => (
                  <div key={idx} style={{ padding: '8px 12px', borderRadius: 10, backgroundColor: 'var(--bg-card)', border: '1px solid var(--border-color)', fontSize: 12 }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, color: 'var(--text-primary)', marginBottom: 2 }}>
                      <span>{rev.author}</span>
                      <span style={{ color: 'var(--text-muted)', fontSize: 10.5 }}>{rev.date}</span>
                    </div>
                    <div style={{ color: 'var(--text-secondary)', fontStyle: 'italic' }}>"{rev.comment}"</div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* =========================================================================
            ORGANIZATION DETAIL VIEW
           ========================================================================= */}
        {isOrg && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {/* Overview Card */}
            <div style={{ borderRadius: 14, border: '1px solid var(--border-color)', backgroundColor: 'var(--bg-card)', padding: '16px' }}>
              <div style={{ fontSize: 12, fontWeight: 800, color: 'var(--text-primary)', marginBottom: 10, display: 'flex', alignItems: 'center', gap: 6 }}>
                <Shield size={16} color="#10b981" /> Organization Profile & Governance
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, fontSize: 12.5 }}>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Coordinator:</span> <strong>{item.coordinator_name || 'Amit Sharma (Director)'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Headquarters:</span> <strong>{item.city || 'Ahmedabad, Gujarat'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Sport Coverage:</span> <strong>{item.sport || 'Cricket, Football, Badminton'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Active Tournaments:</span> <strong>{item.active_tournaments_count || 3} Leagues</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Assigned Head Coach:</span> <strong>{item.selected_coach_name || 'Coach Rahul Prajapati'}</strong></div>
                <div><span style={{ color: 'var(--text-muted)', fontWeight: 600 }}>Contact Email:</span> <strong>{item.email || 'events@gtusports.ac.in'}</strong></div>
              </div>
            </div>

            {/* Exclusive Organization Privileges */}
            <div style={{ borderRadius: 14, border: '1px solid #bbf7d0', backgroundColor: '#f0fdf4', padding: '14px 16px' }}>
              <div style={{ fontSize: 12, fontWeight: 800, color: '#15803d', marginBottom: 6, display: 'flex', alignItems: 'center', gap: 6 }}>
                <CheckCircle2 size={15} color="#16a34a" /> Authorized Rights & Powers
              </div>
              <ul style={{ margin: 0, paddingLeft: 18, fontSize: 12, color: '#166534', lineHeight: 1.6 }}>
                <li><strong>Exclusive Ground Booking:</strong> Only certified organizations have authorization to book university grounds and indoor arenas.</li>
                <li><strong>Coach Allocation:</strong> Power to inspect coach performance history and hire coaches for regional squads.</li>
                <li><strong>Equipment Procurement:</strong> Submits verified team equipment requests directly to Central Admin for allocation.</li>
              </ul>
            </div>
          </div>
        )}

        {/* Modal Footer Actions */}
        <div style={{ marginTop: 20, paddingTop: 16, borderTop: '1px solid var(--border-color)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10 }}>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>
            System ID: <code>{item.username || 'SYS-ORG'}</code>
          </div>
          <div style={{ display: 'flex', gap: 10 }}>
            {item.username && currentUsername !== item.username && (
              <button
                onClick={() => {
                  if (onSwitchRole) onSwitchRole(item.username);
                  onClose();
                }}
                className="btn-secondary"
                style={{ fontSize: 12, padding: '7px 14px' }}
              >
                Log In as {item.name.split(' ')[0]}
              </button>
            )}
            <button
              onClick={onClose}
              className="btn-primary"
              style={{ fontSize: 12, padding: '7px 16px' }}
            >
              Close Details
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

