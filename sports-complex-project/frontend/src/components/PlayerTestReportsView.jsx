import React, { useState, useEffect } from 'react';
import { sportsAPI } from '../api';
import {
  FileText, Plus, User, HeartPulse, Activity, Zap, CheckCircle2,
  Calendar, Star, AlertCircle, Sparkles, X, Check, Save
} from 'lucide-react';
import { handleImageFallback } from '../imageHelper';

export default function PlayerTestReportsView({ user, players, onRefresh }) {
  const [reports, setReports] = useState([
    {
      id: 1,
      player_name: 'Sahil Shankhala',
      player_username: 'player_sahil',
      coach_name: 'Rahul Prajapati',
      fitness_index: 95,
      sprint_100m_sec: 11.20,
      yoyo_stamina_level: 19.2,
      agility_score: 94,
      technical_rating: 96,
      coach_remarks: 'Elite match readiness. High composure under pressure, explosive sprint between wickets, and exceptional leadership.',
      test_date: new Date().toISOString().split('T')[0],
      avatar: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=150',
    },
    {
      id: 2,
      player_name: 'Rahul Kumar',
      player_username: 'rahul',
      coach_name: 'Rahul Prajapati',
      fitness_index: 91,
      sprint_100m_sec: 11.40,
      yoyo_stamina_level: 18.2,
      agility_score: 89,
      technical_rating: 89,
      coach_remarks: 'Solid all-round performance. Actively completed 3 out of 5 scheduled match rotations. Excellent catching reflex.',
      test_date: new Date().toISOString().split('T')[0],
      avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150',
    },
    {
      id: 3,
      player_name: 'Priya Patel',
      player_username: 'player_priya',
      coach_name: 'Rahul Prajapati',
      fitness_index: 97,
      sprint_100m_sec: 11.00,
      yoyo_stamina_level: 19.8,
      agility_score: 98,
      technical_rating: 98,
      coach_remarks: 'National-level badminton agility. Outstanding wrist flexion and drop shot recovery speed.',
      test_date: new Date().toISOString().split('T')[0],
      avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150',
    },
    {
      id: 4,
      player_name: 'Rohit Verma',
      player_username: 'player_rohit',
      coach_name: 'Rahul Prajapati',
      fitness_index: 88,
      sprint_100m_sec: 11.85,
      yoyo_stamina_level: 17.5,
      agility_score: 86,
      technical_rating: 90,
      coach_remarks: 'Strong run-up rhythm for fast bowling. Working on post-spell stamina recovery and middle overs economy.',
      test_date: new Date().toISOString().split('T')[0],
      avatar: 'https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?w=150',
    }
  ]);

  const [showAddModal, setShowAddModal] = useState(false);
  const [saving, setSaving] = useState(false);
  const [successMsg, setSuccessMsg] = useState('');

  const [form, setForm] = useState({
    player_name: 'Sahil Shankhala',
    fitness_index: 92,
    sprint_100m_sec: 11.4,
    yoyo_stamina_level: 18.5,
    agility_score: 90,
    technical_rating: 92,
    coach_remarks: 'Match ready, disciplined practice ethics.',
  });

  const isCoach = user && ['COACH', 'ADMIN'].includes(user.role);
  const isPlayer = user?.role === 'PLAYER';

  const displayedReports = isPlayer
    ? reports.filter(r => r.player_username === user?.username || r.player_name.toLowerCase().includes(user?.full_name?.toLowerCase() || ''))
    : reports;

  const handleCreate = (e) => {
    e.preventDefault();
    setSaving(true);
    const newReport = {
      id: Date.now(),
      player_name: form.player_name,
      player_username: 'player_' + form.player_name.toLowerCase().split(' ')[0],
      coach_name: user?.full_name || 'Coach Rahul Prajapati',
      fitness_index: parseInt(form.fitness_index),
      sprint_100m_sec: parseFloat(form.sprint_100m_sec),
      yoyo_stamina_level: parseFloat(form.yoyo_stamina_level),
      agility_score: parseInt(form.agility_score),
      technical_rating: parseInt(form.technical_rating),
      coach_remarks: form.coach_remarks,
      test_date: new Date().toISOString().split('T')[0],
      avatar: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=150',
    };
    setReports([newReport, ...reports]);
    setShowAddModal(false);
    setSaving(false);
    setSuccessMsg(`Evaluation report for ${form.player_name} saved!`);
    setTimeout(() => setSuccessMsg(''), 4000);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 1200, margin: '0 auto' }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <FileText color="var(--accent-primary)" size={28} /> Athlete Fitness & Physical Test Reports
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13, margin: '4px 0 0 0' }}>
            {isCoach
              ? 'Coach Privileges: Conduct physical fitness benchmarks, sprint timings, stamina evaluations, and record player test evaluations.'
              : 'Official athletic test evaluation card prepared and verified by the Head Coach.'}
          </p>
        </div>

        {isCoach && (
          <button onClick={() => setShowAddModal(true)} className="btn-primary" style={{ gap: 8 }}>
            <Plus size={16} /> Prepare New Test Report
          </button>
        )}
      </div>

      {successMsg && (
        <div style={{ padding: '12px 16px', borderRadius: 12, backgroundColor: '#ecfdf5', color: '#065f46', border: '1px solid #a7f3d0', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}>
          <CheckCircle2 size={16} color="#059669" /> {successMsg}
        </div>
      )}

      {/* Reports Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 320px), 1fr))', gap: 20 }}>
        {displayedReports.length > 0 ? (
          displayedReports.map((rep) => (
            <div key={rep.id} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 14 }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                    <img
                      src={rep.avatar}
                      alt={rep.player_name}
                      onError={(e) => handleImageFallback(e, 'player', 'SS')}
                      style={{ width: 50, height: 50, borderRadius: '50%', objectFit: 'cover', border: '2px solid var(--accent-primary)' }}
                    />
                    <div>
                      <h3 style={{ fontSize: 17, fontWeight: 900, margin: 0, color: 'var(--text-primary)' }}>{rep.player_name}</h3>
                      <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>Evaluated by {rep.coach_name}</div>
                    </div>
                  </div>
                  <span style={{ fontSize: 11, fontWeight: 800, padding: '3px 8px', borderRadius: 10, backgroundColor: '#eff6ff', color: '#1d4ed8' }}>
                    {rep.test_date}
                  </span>
                </div>

                {/* Score Grid */}
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10, marginBottom: 14 }}>
                  <div style={{ padding: '10px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>Overall Fitness</div>
                    <div style={{ fontSize: 17, fontWeight: 900, color: '#10b981', marginTop: 2 }}>{rep.fitness_index}%</div>
                  </div>
                  <div style={{ padding: '10px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>100m Sprint Time</div>
                    <div style={{ fontSize: 17, fontWeight: 900, color: 'var(--accent-primary)', marginTop: 2 }}>{rep.sprint_100m_sec}s</div>
                  </div>
                  <div style={{ padding: '10px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>Yo-Yo Stamina</div>
                    <div style={{ fontSize: 17, fontWeight: 900, color: '#f59e0b', marginTop: 2 }}>Level {rep.yoyo_stamina_level}</div>
                  </div>
                  <div style={{ padding: '10px', borderRadius: 10, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', textAlign: 'center' }}>
                    <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 700 }}>Technical Rating</div>
                    <div style={{ fontSize: 17, fontWeight: 900, color: '#8b5cf6', marginTop: 2 }}>{rep.technical_rating} / 100</div>
                  </div>
                </div>

                {/* Coach Assessment */}
                <div style={{ padding: '12px 14px', borderRadius: 12, backgroundColor: 'var(--bg-card-subtle)', border: '1px solid var(--border-color)', fontSize: 12, lineHeight: 1.5, color: 'var(--text-secondary)' }}>
                  <div style={{ fontWeight: 800, color: 'var(--text-primary)', marginBottom: 4 }}>Coach's Assessment & Verdict:</div>
                  "{rep.coach_remarks}"
                </div>
              </div>

              <div style={{ fontSize: 11, color: '#059669', fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6, paddingTop: 12, borderTop: '1px solid var(--border-color)', marginTop: 14 }}>
                <CheckCircle2 size={13} color="#10b981" /> Verified by Head Coach for Tournament Selection
              </div>
            </div>
          ))
        ) : (
          <div className="card" style={{ textAlign: 'center', padding: 36, color: 'var(--text-muted)' }}>
            No test reports found for your profile. Your coach will evaluate your fitness test soon.
          </div>
        )}
      </div>

      {/* Add Report Modal */}
      {showAddModal && (
        <div className="modal-overlay" onClick={() => setShowAddModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 480 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
                <FileText size={20} color="var(--accent-primary)" /> Prepare Player Test Report
              </h3>
              <button onClick={() => setShowAddModal(false)}><X size={20} /></button>
            </div>

            <form onSubmit={handleCreate} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Select Player</label>
                <select
                  value={form.player_name}
                  onChange={(e) => setForm({ ...form, player_name: e.target.value })}
                  style={{ width: '100%' }}
                >
                  <option value="Sahil Shankhala">Sahil Shankhala (Cricket Captain)</option>
                  <option value="Rahul Kumar">Rahul Kumar (All-Rounder)</option>
                  <option value="Priya Patel">Priya Patel (Badminton)</option>
                  <option value="Rohit Verma">Rohit Verma (Fast Bowler)</option>
                </select>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Fitness Index (0-100%)</label>
                  <input
                    type="number"
                    min="50"
                    max="100"
                    value={form.fitness_index}
                    onChange={(e) => setForm({ ...form, fitness_index: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>100m Sprint Time (sec)</label>
                  <input
                    type="number"
                    step="0.05"
                    value={form.sprint_100m_sec}
                    onChange={(e) => setForm({ ...form, sprint_100m_sec: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Yo-Yo Stamina Level</label>
                  <input
                    type="number"
                    step="0.1"
                    value={form.yoyo_stamina_level}
                    onChange={(e) => setForm({ ...form, yoyo_stamina_level: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Technical Rating (0-100)</label>
                  <input
                    type="number"
                    min="50"
                    max="100"
                    value={form.technical_rating}
                    onChange={(e) => setForm({ ...form, technical_rating: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Coach Assessment & Remarks</label>
                <textarea
                  rows="3"
                  value={form.coach_remarks}
                  onChange={(e) => setForm({ ...form, coach_remarks: e.target.value })}
                  style={{ width: '100%', borderRadius: 8, padding: 10, fontSize: 12.5 }}
                />
              </div>

              <button type="submit" disabled={saving} className="btn-primary" style={{ justifyContent: 'center', marginTop: 6 }}>
                {saving ? 'Saving Report...' : 'Publish Test Report'}
              </button>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

