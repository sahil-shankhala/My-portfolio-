import React from 'react';
import { sportsAPI } from '../api';
import {
  Bell, Check, Radio, Trophy, Calendar, Package, Info
} from 'lucide-react';

export default function NotificationsView({ notifications, onRefresh }) {
  const handleMarkRead = async (id) => {
    try {
      await sportsAPI.markNotificationRead(id);
      onRefresh();
    } catch (err) {
      console.error(err);
    }
  };

  const getIcon = (cat) => {
    switch (cat) {
      case 'MATCH': return <Radio size={18} color="#ef4444" />;
      case 'TOURNAMENT': return <Trophy size={18} color="#f59e0b" />;
      case 'BOOKING': return <Calendar size={18} color="#06b6d4" />;
      case 'EQUIPMENT': return <Package size={18} color="#8b5cf6" />;
      default: return <Info size={18} color="#3b82f6" />;
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 840, margin: '0 auto' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Bell color="var(--accent-primary)" size={26} /> Sports Complex Alerts & Notices
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13 }}>
            Official announcements, schedule changes, match alerts, and booking updates
          </p>
        </div>
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
        {notifications.map((notif) => (
          <div
            key={notif.id}
            className="card"
            style={{
              padding: '16px 20px',
              display: 'flex',
              gap: 16,
              alignItems: 'flex-start',
              backgroundColor: notif.is_read ? 'var(--bg-card)' : 'var(--accent-primary-subtle)',
              borderColor: notif.is_read ? 'var(--border-color)' : 'var(--accent-primary)',
            }}
          >
            <div style={{
              width: 40,
              height: 40,
              borderRadius: 10,
              backgroundColor: 'var(--bg-card)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              boxShadow: 'var(--shadow-sm)'
            }}>
              {getIcon(notif.category)}
            </div>

            <div style={{ flex: 1 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 4 }}>
                <span className="badge badge-upcoming" style={{ fontSize: 10.5 }}>
                  {notif.category}
                </span>
                <span style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                  {new Date(notif.created_at).toLocaleString([], { hour: '2-digit', minute: '2-digit', day: 'numeric', month: 'short' })}
                </span>
              </div>

              <h4 style={{ fontSize: 15, fontWeight: 800, marginBottom: 4 }}>{notif.title}</h4>
              <p style={{ fontSize: 13, color: 'var(--text-secondary)', lineHeight: 1.5 }}>
                {notif.message}
              </p>
            </div>

            {!notif.is_read && (
              <button
                onClick={() => handleMarkRead(notif.id)}
                className="btn-secondary"
                style={{ padding: '6px 10px', fontSize: 11.5 }}
                title="Mark as read"
              >
                <Check size={14} /> Read
              </button>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

