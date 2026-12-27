import React, { useState } from 'react';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';
import {
  Calendar, MapPin, CheckCircle, Clock, XCircle, Plus, X, Check
} from 'lucide-react';

export default function GroundBookingsView({ bookings, user, onRefresh }) {
  const [showModal, setShowModal] = useState(false);
  const [form, setForm] = useState({
    facility_name: 'Main Cricket Oval & Practice Nets',
    facility_type: 'Outdoor Cricket Ground',
    booking_date: new Date().toISOString().split('T')[0],
    start_time: '07:00',
    end_time: '09:30',
    purpose: 'College Cricket Team Match Simulation Practice',
  });
  const [saving, setSaving] = useState(false);

  const canBook = user && (user.role === 'ORGANIZER' || user.role === 'ORGANIZATION');
  const canApprove = user && user.role === 'ADMIN';

  const handleCreate = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      await sportsAPI.createBooking({
        ...form,
        booked_by: user?.id || 1,
      });
      setShowModal(false);
      onRefresh();
    } catch (err) {
      console.error(err);
    } finally {
      setSaving(false);
    }
  };

  const handleStatusChange = async (id, status) => {
    try {
      await sportsAPI.updateBookingStatus(id, status, `Updated by ${user?.role || 'Admin'}`);
      onRefresh();
    } catch (err) {
      console.error(err);
    }
  };

  const facilities = [
    { name: 'Main Cricket Oval & Practice Nets', type: 'Outdoor Cricket Ground', image: 'https://images.unsplash.com/photo-1540747913346-19e32dc3e97e?w=400', capacity: '1,500 Spectators' },
    { name: 'Synthetic Football Astro Turf A', type: 'Outdoor Football Field', image: 'https://images.unsplash.com/photo-1508098682722-e99c43a406b2?w=400', capacity: 'Floodlight Enabled' },
    { name: 'Indoor Badminton Wooden Court 1', type: 'Indoor Court', image: 'https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?w=400', capacity: 'Air Conditioned' },
    { name: 'Basketball FIBA Arena', type: 'Indoor/Outdoor Court', image: 'https://images.unsplash.com/photo-1546519638-68e109498ffc?w=400', capacity: 'Hardcourt Surface' },
  ];

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Calendar color="var(--accent-primary)" size={26} /> Sports Grounds & Facility Booking
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13 }}>
            Reserve university sports complexes, cricket pitches, badminton courts, and turf fields
          </p>
        </div>

        {canBook && (
          <button onClick={() => setShowModal(true)} className="btn-primary">
            <Plus size={16} /> Book Facility / Ground
          </button>
        )}
      </div>

      {/* Facilities Showcase Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 250px), 1fr))', gap: 16 }}>
        {facilities.map((fac, idx) => (
          <div key={idx} className="card" style={{ padding: 0, overflow: 'hidden' }}>
            <img
              src={fac.image}
              alt={fac.name}
              onError={(e) => handleImageFallback(e, 'facility', fac.name.substring(0, 2).toUpperCase())}
              style={{ width: '100%', height: 120, objectFit: 'cover' }}
            />
            <div style={{ padding: 14 }}>
              <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--accent-primary)', textTransform: 'uppercase' }}>
                {fac.type}
              </div>
              <h4 style={{ fontSize: 14, fontWeight: 800, marginTop: 2 }}>{fac.name}</h4>
              <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>
                ✨ {fac.capacity}
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Bookings List Table */}
      <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
        <div style={{ padding: '16px 20px', borderBottom: '1px solid var(--border-color)', fontWeight: 700, fontSize: 15 }}>
          Facility Booking Requests & Approvals
        </div>

        <div className="table-responsive" style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13.5 }}>
            <thead>
              <tr style={{ backgroundColor: 'var(--bg-card-subtle)', borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)', fontSize: 12, textTransform: 'uppercase' }}>
                <th style={{ padding: '12px 20px' }}>Facility</th>
                <th style={{ padding: '12px 16px' }}>Booked By</th>
                <th style={{ padding: '12px 16px' }}>Date & Timing</th>
                <th style={{ padding: '12px 16px' }}>Purpose</th>
                <th style={{ padding: '12px 16px' }}>Status</th>
                {canApprove && <th style={{ padding: '12px 20px', textAlign: 'center' }}>Admin Action</th>}
              </tr>
            </thead>
            <tbody>
              {bookings.map((b) => (
                <tr key={b.id} style={{ borderBottom: '1px solid var(--border-color)' }}>
                  <td style={{ padding: '14px 20px' }}>
                    <div style={{ fontWeight: 700 }}>{b.facility_name}</div>
                    <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>{b.facility_type}</div>
                  </td>
                  <td style={{ padding: '14px 16px', fontWeight: 600 }}>
                    {b.booked_by_name || 'Coach / Athlete'}
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <div style={{ fontWeight: 600 }}>📅 {b.booking_date}</div>
                    <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>⏱️ {b.start_time} - {b.end_time}</div>
                  </td>
                  <td style={{ padding: '14px 16px', color: 'var(--text-secondary)' }}>
                    {b.purpose}
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <span className={`badge ${b.status === 'APPROVED' ? 'badge-completed' : b.status === 'REJECTED' ? 'badge-live' : 'badge-warning'}`}>
                      {b.status}
                    </span>
                  </td>
                  {canApprove && (
                    <td style={{ padding: '14px 20px', textAlign: 'center' }}>
                      {b.status === 'PENDING' ? (
                        <div style={{ display: 'inline-flex', gap: 6 }}>
                          <button
                            onClick={() => handleStatusChange(b.id, 'APPROVED')}
                            className="btn-success"
                          >
                            <Check size={14} /> Approve
                          </button>
                          <button
                            onClick={() => handleStatusChange(b.id, 'REJECTED')}
                            className="btn-danger"
                          >
                            <X size={14} /> Reject
                          </button>
                        </div>
                      ) : (
                        <span style={{ fontSize: 12, color: 'var(--text-muted)' }}>Decision Recorded</span>
                      )}
                    </td>
                  )}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Book Facility Modal */}
      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800 }}>Book Sports Complex Facility</h3>
              <button onClick={() => setShowModal(false)}><X size={20} /></button>
            </div>

            <form onSubmit={handleCreate} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Select Facility</label>
                <select
                  value={form.facility_name}
                  onChange={(e) => setForm({ ...form, facility_name: e.target.value })}
                  style={{ width: '100%' }}
                >
                  <option value="Main Cricket Oval & Practice Nets">Main Cricket Oval & Practice Nets</option>
                  <option value="Synthetic Football Astro Turf A">Synthetic Football Astro Turf A</option>
                  <option value="Indoor Badminton Wooden Court 1">Indoor Badminton Wooden Court 1</option>
                  <option value="Basketball FIBA Arena">Basketball FIBA Arena</option>
                  <option value="Olympic Swimming Complex">Olympic Swimming Complex</option>
                </select>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Date</label>
                  <input
                    type="date"
                    required
                    value={form.booking_date}
                    onChange={(e) => setForm({ ...form, booking_date: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Start Time</label>
                  <input
                    type="time"
                    required
                    value={form.start_time}
                    onChange={(e) => setForm({ ...form, start_time: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>End Time</label>
                <input
                  type="time"
                  required
                  value={form.end_time}
                  onChange={(e) => setForm({ ...form, end_time: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Purpose / Event Name</label>
                <textarea
                  rows={2}
                  required
                  placeholder="e.g. Inter-college friendly match practice"
                  value={form.purpose}
                  onChange={(e) => setForm({ ...form, purpose: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                <button type="button" onClick={() => setShowModal(false)} className="btn-secondary">Cancel</button>
                <button type="submit" disabled={saving} className="btn-primary">
                  <Check size={16} /> {saving ? 'Submitting...' : 'Submit Booking Request'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

