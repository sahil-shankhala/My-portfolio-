import React, { useState, useEffect } from 'react';
import {
  MessageSquare, Send, CheckCircle2, Clock, AlertCircle, HelpCircle, ShieldAlert, Building2, UserCheck, Shield
} from 'lucide-react';
import { sportsAPI } from '../api';

export default function FeedbackView({ user, onRefresh }) {
  const [feedbacks, setFeedbacks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeFilter, setActiveFilter] = useState('ALL');
  const [replyText, setReplyText] = useState({});
  const [submittingReply, setSubmittingReply] = useState({});

  const userRole = user?.role || 'PLAYER';
  const isCoach = userRole === 'COACH';
  const isOrg = userRole === 'ORGANIZER' || userRole === 'ORGANIZATION';
  const isAdmin = userRole === 'ADMIN';
  const isPlayer = userRole === 'PLAYER';

  // Determine default target role based on sender role
  // Coach -> ORGANIZER
  // Player -> COACH (or ORGANIZER)
  // Organizer -> ADMIN
  const defaultTarget = isCoach ? 'ORGANIZER' : isOrg ? 'ADMIN' : 'COACH';

  const [form, setForm] = useState({
    name: user?.full_name || '',
    email: user?.email || '',
    target_role: defaultTarget,
    category: 'GENERAL',
    subject: '',
    message: '',
  });

  const [submittedMessage, setSubmittedMessage] = useState(null);

  const fetchFeedbacks = async () => {
    try {
      setLoading(true);
      const params = user ? { user: user.id, role: user.role } : { role: 'GUEST' };
      const res = await sportsAPI.getFeedback(params);
      setFeedbacks(res.data);
    } catch (e) {
      console.error('Failed to load feedback', e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchFeedbacks();
  }, [user?.id, user?.role]);

  const getFilterButtons = () => {
    if (isAdmin) return ['ALL', 'PENDING', 'RESOLVED', 'TO_ADMIN', 'TO_ORG', 'TO_COACH'];
    if (isOrg) return ['ALL', 'PENDING', 'RESOLVED', 'TO_ORG'];
    if (isCoach) return ['ALL', 'PENDING', 'RESOLVED', 'TO_COACH'];
    return ['ALL', 'PENDING', 'RESOLVED'];
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!form.subject || !form.message) return;
    try {
      await sportsAPI.submitFeedback({
        name: form.name || user?.full_name || 'Sports Portal Member',
        email: form.email || user?.email || 'user@sportscomplex.edu',
        sender_role: userRole,
        target_role: form.target_role,
        category: form.category,
        subject: form.subject,
        message: form.message,
      });
      setSubmittedMessage(`Your inquiry has been routed to ${form.target_role === 'ADMIN' ? 'Sports Administration' : form.target_role === 'ORGANIZER' ? 'Tournament Organization' : 'Head Coach'}!`);
      setForm({
        name: user?.full_name || '',
        email: user?.email || '',
        target_role: defaultTarget,
        category: 'GENERAL',
        subject: '',
        message: '',
      });
      fetchFeedbacks();
      if (onRefresh) onRefresh();
      setTimeout(() => setSubmittedMessage(null), 5000);
    } catch (e) {
      console.error(e);
    }
  };

  const handleReply = async (id) => {
    const text = replyText[id];
    if (!text) return;
    try {
      setSubmittingReply({ ...submittingReply, [id]: true });
      await sportsAPI.replyFeedback(id, text, 'RESOLVED');
      setReplyText({ ...replyText, [id]: '' });
      fetchFeedbacks();
      if (onRefresh) onRefresh();
    } catch (e) {
      console.error(e);
    } finally {
      setSubmittingReply({ ...submittingReply, [id]: false });
    }
  };

  const filteredFeedbacks = feedbacks.filter((fb) => {
    if (activeFilter === 'ALL') return true;
    if (activeFilter === 'PENDING') return fb.status === 'PENDING';
    if (activeFilter === 'RESOLVED') return fb.status === 'RESOLVED';
    if (activeFilter === 'TO_ADMIN') return fb.target_role === 'ADMIN';
    if (activeFilter === 'TO_ORG') return fb.target_role === 'ORGANIZER';
    if (activeFilter === 'TO_COACH') return fb.target_role === 'COACH';
    return fb.category === activeFilter;
  });

  return (
    <div style={{ maxWidth: 1200, margin: '0 auto', padding: '12px 8px' }}>
      {/* Header */}
      <div style={{ marginBottom: 24, display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 12 }}>
        <div>
          <h1 style={{ fontSize: 26, fontWeight: 800, margin: '0 0 6px 0', display: 'flex', alignItems: 'center', gap: 10 }}>
            <MessageSquare color="var(--accent-primary, #2563eb)" size={28} />
            Sports Inquiries & Grievances Communication Channel
          </h1>
          <p style={{ margin: 0, color: 'var(--text-secondary, #64748b)', fontSize: 13.5 }}>
            Hierarchical communication: Player ➔ Coach / Organization • Coach ➔ Organization • Organization ➔ Admin
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8 }}>
          <span style={{ fontSize: 13, background: 'var(--accent-primary-subtle, #eff6ff)', color: 'var(--accent-primary, #1d4ed8)', padding: '6px 14px', borderRadius: 20, fontWeight: 700, border: '1px solid var(--border-color)' }}>
            {feedbacks.length} Total Inquiries
          </span>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 300px), 1fr))', gap: 20 }}>
        {/* Left column: Submit Inquiries Form */}
        <div>
          <div style={{ background: 'var(--bg-card, #ffffff)', border: '1.5px solid var(--border-color, #e2e8f0)', borderRadius: 16, padding: 22, boxShadow: 'var(--shadow-sm)' }}>
            <h2 style={{ fontSize: 18, fontWeight: 700, margin: '0 0 16px 0', display: 'flex', alignItems: 'center', gap: 8 }}>
              <HelpCircle color="var(--accent-primary, #2563eb)" size={20} />
              Send Inquiry / Official Request
            </h2>

            {submittedMessage && (
              <div style={{ background: '#ecfdf5', border: '1px solid #a7f3d0', color: '#065f46', padding: '12px 16px', borderRadius: 10, marginBottom: 16, fontSize: 13.5, display: 'flex', alignItems: 'center', gap: 8 }}>
                <CheckCircle2 size={18} color="#059669" />
                {submittedMessage}
              </div>
            )}

            <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              {/* Recipient Hierarchy Selector */}
              <div>
                <label style={{ display: 'block', fontSize: 12, fontWeight: 800, marginBottom: 6, color: 'var(--text-secondary)' }}>
                  Send Inquiry Directly To:
                </label>
                {isCoach ? (
                  <div style={{
                    padding: '10px 12px',
                    borderRadius: 8,
                    background: 'var(--bg-card-subtle)',
                    border: '1.5px solid var(--accent-primary)',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 8,
                    fontSize: 13,
                    fontWeight: 700,
                  }}>
                    <Building2 size={16} color="var(--accent-primary)" />
                    <span>Tournament Organization (Mandatory routing for Coaches)</span>
                  </div>
                ) : isOrg ? (
                  <div style={{
                    padding: '10px 12px',
                    borderRadius: 8,
                    background: 'var(--bg-card-subtle)',
                    border: '1.5px solid var(--accent-primary)',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 8,
                    fontSize: 13,
                    fontWeight: 700,
                  }}>
                    <ShieldAlert size={16} color="#ef4444" />
                    <span>Sports Administration / Director (Official Escalation)</span>
                  </div>
                ) : isPlayer ? (
                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
                    <button
                      type="button"
                      onClick={() => setForm({ ...form, target_role: 'COACH' })}
                      style={{
                        padding: '10px 12px',
                        borderRadius: 8,
                        border: form.target_role === 'COACH' ? '2px solid #10b981' : '1px solid var(--border-color)',
                        background: form.target_role === 'COACH' ? 'rgba(16, 185, 129, 0.1)' : 'var(--bg-card-subtle)',
                        cursor: 'pointer',
                        textAlign: 'left',
                        display: 'flex',
                        alignItems: 'center',
                        gap: 8,
                      }}
                    >
                      <UserCheck size={16} color="#10b981" />
                      <div>
                        <div style={{ fontSize: 12.5, fontWeight: 800, color: 'var(--text-primary)' }}>To Coach</div>
                        <div style={{ fontSize: 10.5, color: 'var(--text-muted)' }}>Training & selection</div>
                      </div>
                    </button>

                    <button
                      type="button"
                      onClick={() => setForm({ ...form, target_role: 'ORGANIZER' })}
                      style={{
                        padding: '10px 12px',
                        borderRadius: 8,
                        border: form.target_role === 'ORGANIZER' ? '2px solid #8b5cf6' : '1px solid var(--border-color)',
                        background: form.target_role === 'ORGANIZER' ? 'rgba(139, 92, 246, 0.1)' : 'var(--bg-card-subtle)',
                        cursor: 'pointer',
                        textAlign: 'left',
                        display: 'flex',
                        alignItems: 'center',
                        gap: 8,
                      }}
                    >
                      <Building2 size={16} color="#8b5cf6" />
                      <div>
                        <div style={{ fontSize: 12.5, fontWeight: 800, color: 'var(--text-primary)' }}>To Organization</div>
                        <div style={{ fontSize: 10.5, color: 'var(--text-muted)' }}>Tournaments & venue</div>
                      </div>
                    </button>
                  </div>
                ) : (
                  <select
                    value={form.target_role}
                    onChange={(e) => setForm({ ...form, target_role: e.target.value })}
                    style={{ width: '100%', padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)' }}
                  >
                    <option value="ORGANIZER">Organization</option>
                    <option value="COACH">Coach</option>
                    <option value="ADMIN">Sports Admin</option>
                  </select>
                )}
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ display: 'block', fontSize: 12, fontWeight: 700, marginBottom: 6, color: 'var(--text-secondary)' }}>Your Name</label>
                  <input
                    type="text"
                    value={form.name}
                    onChange={(e) => setForm({ ...form, name: e.target.value })}
                    required
                    style={{ width: '100%', padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', fontSize: 13.5 }}
                  />
                </div>
                <div>
                  <label style={{ display: 'block', fontSize: 12, fontWeight: 700, marginBottom: 6, color: 'var(--text-secondary)' }}>Email</label>
                  <input
                    type="email"
                    value={form.email}
                    onChange={(e) => setForm({ ...form, email: e.target.value })}
                    required
                    style={{ width: '100%', padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', fontSize: 13.5 }}
                  />
                </div>
              </div>

              <div>
                <label style={{ display: 'block', fontSize: 12, fontWeight: 700, marginBottom: 6, color: 'var(--text-secondary)' }}>Category</label>
                <select
                  value={form.category}
                  onChange={(e) => setForm({ ...form, category: e.target.value })}
                  style={{ width: '100%', padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', fontSize: 13.5 }}
                >
                  <option value="GENERAL">General Inquiry / Question</option>
                  <option value="COACHING">Coaching & Training Drill Query</option>
                  <option value="EQUIPMENT">Equipment Requirement / Gear Request</option>
                  <option value="GROUND">Ground & Facility Scheduling</option>
                  <option value="TOURNAMENT">Tournament Participation & Squad Notice</option>
                </select>
              </div>

              <div>
                <label style={{ display: 'block', fontSize: 12, fontWeight: 700, marginBottom: 6, color: 'var(--text-secondary)' }}>Subject</label>
                <input
                  type="text"
                  placeholder="e.g. Squad selection for Inter-College Championship"
                  value={form.subject}
                  onChange={(e) => setForm({ ...form, subject: e.target.value })}
                  required
                  style={{ width: '100%', padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', fontSize: 13.5 }}
                />
              </div>

              <div>
                <label style={{ display: 'block', fontSize: 12, fontWeight: 700, marginBottom: 6, color: 'var(--text-secondary)' }}>Detailed Inquiry Message</label>
                <textarea
                  rows={4}
                  placeholder="Write message details..."
                  value={form.message}
                  onChange={(e) => setForm({ ...form, message: e.target.value })}
                  required
                  style={{ width: '100%', padding: '10px 12px', borderRadius: 8, border: '1px solid var(--border-color)', fontSize: 13.5, fontFamily: 'inherit' }}
                />
              </div>

              <button
                type="submit"
                className="btn-primary"
                style={{ padding: '12px 18px', fontWeight: 700, fontSize: 14, justifyContent: 'center', gap: 8 }}
              >
                <Send size={16} />
                Send Inquiry to {form.target_role === 'ADMIN' ? 'Admin' : form.target_role === 'ORGANIZER' ? 'Organization' : 'Coach'}
              </button>
            </form>
          </div>
        </div>

        {/* Right column: Inquiries List & Approvals / Replies */}
        <div>
          {/* Filters */}
          <div style={{ display: 'flex', gap: 8, marginBottom: 16, overflowX: 'auto', paddingBottom: 4 }}>
            {getFilterButtons().map((filter) => (
              <button
                key={filter}
                onClick={() => setActiveFilter(filter)}
                style={{
                  padding: '6px 14px',
                  borderRadius: 20,
                  fontSize: 12,
                  fontWeight: 700,
                  cursor: 'pointer',
                  border: activeFilter === filter ? '2px solid var(--accent-primary)' : '1px solid var(--border-color)',
                  background: activeFilter === filter ? 'var(--accent-primary-subtle)' : 'transparent',
                  color: activeFilter === filter ? 'var(--accent-primary)' : 'var(--text-secondary)',
                }}
              >
                {filter === 'TO_ORG' ? 'To Organization' : filter === 'TO_COACH' ? 'To Coach' : filter === 'TO_ADMIN' ? 'To Admin' : filter}
              </button>
            ))}
          </div>

          {loading ? (
            <p style={{ color: 'var(--text-muted)' }}>Loading records...</p>
          ) : filteredFeedbacks.length === 0 ? (
            <div style={{ textAlign: 'center', padding: 40, background: 'var(--bg-card)', borderRadius: 16, border: '1px solid var(--border-color)' }}>
              <CheckCircle2 size={36} color="#10b981" style={{ margin: '0 auto 10px' }} />
              <p style={{ margin: 0, fontWeight: 700 }}>No inquiries matching this filter</p>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              {filteredFeedbacks.map((fb) => (
                <div
                  key={fb.id}
                  style={{
                    background: 'var(--bg-card, #ffffff)',
                    border: '1px solid var(--border-color, #e2e8f0)',
                    borderRadius: 14,
                    padding: 18,
                    boxShadow: 'var(--shadow-sm)',
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 8 }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
                      {/* Routing badge */}
                      <span style={{
                        fontSize: 10.5,
                        fontWeight: 800,
                        padding: '3px 8px',
                        borderRadius: 6,
                        background: '#e0e7ff',
                        color: '#3730a3',
                      }}>
                        {fb.sender_role || 'MEMBER'} ➔ {fb.target_role || 'ADMIN'}
                      </span>

                      <span style={{
                        fontSize: 10.5,
                        fontWeight: 800,
                        padding: '3px 8px',
                        borderRadius: 6,
                        background: fb.status === 'RESOLVED' ? '#ecfdf5' : '#fffbeb',
                        color: fb.status === 'RESOLVED' ? '#047857' : '#b45309',
                      }}>
                        {fb.status === 'RESOLVED' ? '✔ Resolved' : '⏳ Pending'}
                      </span>
                    </div>

                    <span style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>
                      {new Date(fb.created_at).toLocaleDateString()}
                    </span>
                  </div>

                  <h3 style={{ fontSize: 15.5, fontWeight: 800, margin: '6px 0' }}>{fb.subject}</h3>
                  <p style={{ fontSize: 13.5, color: 'var(--text-secondary)', margin: '0 0 10px 0', lineHeight: 1.5 }}>
                    {fb.message}
                  </p>
                  <p style={{ fontSize: 12, color: 'var(--text-muted)', margin: '0 0 12px 0' }}>
                    From: <strong>{fb.name}</strong> ({fb.email})
                  </p>

                  {/* Reply / Resolution Section */}
                  {fb.admin_reply ? (
                    <div style={{ background: 'var(--bg-card-subtle)', borderLeft: '4px solid #10b981', padding: '10px 14px', borderRadius: '0 8px 8px 0', marginTop: 10 }}>
                      <p style={{ margin: '0 0 4px 0', fontSize: 12, fontWeight: 800, color: '#047857', display: 'flex', alignItems: 'center', gap: 6 }}>
                        <ShieldAlert size={14} /> Official Response / Resolution:
                      </p>
                      <p style={{ margin: 0, fontSize: 13, color: 'var(--text-primary)' }}>{fb.admin_reply}</p>
                    </div>
                  ) : (
                    (isAdmin || isOrg || isCoach) && (
                      <div style={{ marginTop: 12, borderTop: '1px solid var(--border-color)', paddingTop: 12 }}>
                        <div style={{ display: 'flex', gap: 8 }}>
                          <input
                            type="text"
                            placeholder="Type resolution or response..."
                            value={replyText[fb.id] || ''}
                            onChange={(e) => setReplyText({ ...replyText, [fb.id]: e.target.value })}
                            style={{ flex: 1, padding: '8px 12px', borderRadius: 8, border: '1px solid var(--border-color)', fontSize: 13 }}
                          />
                          <button
                            onClick={() => handleReply(fb.id)}
                            disabled={submittingReply[fb.id]}
                            className="btn-success"
                            style={{ padding: '8px 14px', fontSize: 12.5 }}
                          >
                            Resolve
                          </button>
                        </div>
                      </div>
                    )
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
