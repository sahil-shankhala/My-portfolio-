import React, { useState, useEffect } from 'react';
import { sportsAPI } from '../api';
import {
  Package, Plus, Check, X, RefreshCw, AlertCircle, RotateCcw, Filter,
  CheckCircle2, Send, Building2, UserCheck, Edit2, Clock, Trash2
} from 'lucide-react';

export default function EquipmentView({ equipment = [], issues = [], sports = [], user, onRefresh }) {
  const [selectedSport, setSelectedSport] = useState('ALL');
  const [showCoachModal, setShowCoachModal] = useState(false);
  const [showAdminAddModal, setShowAdminAddModal] = useState(false);
  const [editModalItem, setEditModalItem] = useState(null);
  const [denyModalIssue, setDenyModalIssue] = useState(null);
  const [denyReason, setDenyReason] = useState('');
  const [actionError, setActionError] = useState('');
  const [actionSuccess, setActionSuccess] = useState('');
  const [saving, setSaving] = useState(false);

  const isAdmin = user && user.role === 'ADMIN';
  const isOrg = user && (user.role === 'ORGANIZER' || user.role === 'ORGANIZATION');
  const isCoach = user && user.role === 'COACH';
  const isPlayer = user && user.role === 'PLAYER';

  // Coach Requirement Form directed to Organization
  const [coachForm, setCoachForm] = useState({
    sportId: '',
    equipmentId: '',
    quantity: 2,
    urgency: 'HIGH',
    expectedReturn: new Date(Date.now() + 7 * 86400000).toISOString().split('T')[0],
    note: '',
  });

  // Admin New Item Form
  const [newItemForm, setNewItemForm] = useState({
    name: '',
    sport: '',
    total_quantity: 10,
    available_quantity: 10,
    condition: 'EXCELLENT',
    storage_location: 'Central Locker Room Rack A',
  });

  // Admin Edit Item Form
  const [editForm, setEditForm] = useState({
    name: '',
    sport: '',
    total_quantity: 10,
    available_quantity: 10,
    condition: 'GOOD',
    storage_location: '',
  });

  // Sync default sports in forms when sports array loads
  useEffect(() => {
    if (sports && sports.length > 0) {
      if (!coachForm.sportId) {
        setCoachForm(prev => ({ ...prev, sportId: String(sports[0].id) }));
      }
      if (!newItemForm.sport) {
        setNewItemForm(prev => ({ ...prev, sport: sports[0].id }));
      }
    }
  }, [sports]);

  // When coach changes sport, auto-select first matching equipment item
  const coachSportEquipment = equipment.filter(
    (e) => String(e.sport) === String(coachForm.sportId) || e.sport_name?.toLowerCase() === sports.find(s => String(s.id) === String(coachForm.sportId))?.name?.toLowerCase()
  );

  useEffect(() => {
    if (coachSportEquipment.length > 0) {
      setCoachForm(prev => ({ ...prev, equipmentId: String(coachSportEquipment[0].id) }));
    } else {
      setCoachForm(prev => ({ ...prev, equipmentId: '' }));
    }
  }, [coachForm.sportId, equipment]);

  // Toggle Stock Status (In Stock vs Out of Stock / Missing)
  const handleToggleStock = async (item) => {
    setActionError('');
    try {
      const willBeInStock = item.available_quantity === 0;
      await sportsAPI.toggleEquipmentStock(item.id, willBeInStock);
      setActionSuccess(`Stock status for "${item.name}" updated to ${willBeInStock ? 'In Stock' : 'Out of Stock'}.`);
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error('Error toggling stock:', err);
      setActionError(err.response?.data?.error || 'Failed to toggle stock status.');
    }
  };

  // Adjust Stock Quantity (+ or -)
  const handleAdjustStock = async (item, delta) => {
    setActionError('');
    const newQty = Math.max(0, item.available_quantity + delta);
    const newTotal = Math.max(item.total_quantity, newQty);
    try {
      await sportsAPI.updateEquipment(item.id, {
        available_quantity: newQty,
        total_quantity: newTotal,
      });
      onRefresh();
    } catch (err) {
      console.error('Error adjusting stock:', err);
      setActionError(err.response?.data?.available_quantity?.[0] || 'Failed to adjust stock quantity.');
    }
  };

  // Coach submits requirement to Organization
  const handleCoachSubmitRequirement = async (e) => {
    e.preventDefault();
    setActionError('');
    if (!coachForm.equipmentId) {
      setActionError('Please select a cataloged equipment item for the chosen sport.');
      return;
    }
    if (coachForm.quantity < 1) {
      setActionError('Quantity must be at least 1.');
      return;
    }

    setSaving(true);
    try {
      const chosenEq = equipment.find(item => String(item.id) === String(coachForm.equipmentId));
      await sportsAPI.requestEquipment({
        equipment: parseInt(coachForm.equipmentId),
        quantity: parseInt(coachForm.quantity),
        expected_return: coachForm.expectedReturn,
        remarks: `[Coach ➔ Org] ${coachForm.urgency} urgency: ${coachForm.note || 'Required for team match/training.'}`,
      });
      setShowCoachModal(false);
      setCoachForm({
        sportId: sports[0]?.id ? String(sports[0].id) : '',
        equipmentId: '',
        quantity: 2,
        urgency: 'HIGH',
        expectedReturn: new Date(Date.now() + 7 * 86400000).toISOString().split('T')[0],
        note: '',
      });
      setActionSuccess(`Equipment requirement for "${chosenEq?.name || 'item'}" successfully submitted to Organization coordinator!`);
      setTimeout(() => setActionSuccess(''), 5000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.error || err.response?.data?.quantity?.[0] || 'Failed to submit requirement.');
    } finally {
      setSaving(false);
    }
  };

  // Organization forwards requirement to Admin
  const handleForwardToAdmin = async (issueId) => {
    setActionError('');
    try {
      await sportsAPI.updateEquipmentIssueStatus(issueId, 'PENDING_ADMIN', 'Verified by Organization coordinator and forwarded for Admin allocation');
      setActionSuccess('Requirement successfully forwarded to Sports Director for final approval!');
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.error || 'Failed to forward requirement to Admin.');
    }
  };

  // Admin approves issue request
  const handleApprove = async (id) => {
    setActionError('');
    try {
      await sportsAPI.updateEquipmentIssueStatus(id, 'APPROVED', 'Stock allocated by Administration');
      setActionSuccess('Equipment requirement approved and inventory deducted successfully!');
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.error || 'Failed to approve request. Verify current available stock.');
    }
  };

  // Admin marks equipment as returned
  const handleMarkReturned = async (id) => {
    setActionError('');
    try {
      await sportsAPI.updateEquipmentIssueStatus(id, 'RETURNED', 'Returned and verified in good order');
      setActionSuccess('Equipment marked as returned and inventory restored!');
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.error || 'Failed to mark equipment as returned.');
    }
  };

  // Admin denies issue request with reason
  const handleDenySubmit = async (e) => {
    e.preventDefault();
    if (!denyModalIssue) return;
    setActionError('');
    try {
      await sportsAPI.updateEquipmentIssueStatus(denyModalIssue.id, 'REJECTED', denyReason || 'Denied due to high demand or stock shortage');
      setDenyModalIssue(null);
      setDenyReason('');
      setActionSuccess('Requirement rejected and explanation recorded.');
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.error || 'Failed to deny request.');
    }
  };

  // Admin creates new item
  const handleCreateNewItem = async (e) => {
    e.preventDefault();
    setActionError('');
    setSaving(true);
    try {
      await sportsAPI.createEquipment({
        name: newItemForm.name.trim(),
        sport: parseInt(newItemForm.sport) || sports[0]?.id,
        total_quantity: parseInt(newItemForm.total_quantity) || 1,
        available_quantity: parseInt(newItemForm.available_quantity) || 1,
        condition: newItemForm.condition,
        storage_location: newItemForm.storage_location.trim() || 'Central Storage',
      });
      setShowAdminAddModal(false);
      setNewItemForm({
        name: '',
        sport: sports[0]?.id || '',
        total_quantity: 10,
        available_quantity: 10,
        condition: 'EXCELLENT',
        storage_location: 'Central Locker Room Rack A',
      });
      setActionSuccess('New sports equipment successfully added to inventory!');
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.name?.[0] || err.response?.data?.available_quantity?.[0] || 'Failed to create equipment item.');
    } finally {
      setSaving(false);
    }
  };

  // Open Edit Modal
  const handleOpenEdit = (item) => {
    setEditModalItem(item);
    setEditForm({
      name: item.name,
      sport: item.sport,
      total_quantity: item.total_quantity,
      available_quantity: item.available_quantity,
      condition: item.condition,
      storage_location: item.storage_location,
    });
  };

  // Admin saves edited item
  const handleSaveEdit = async (e) => {
    e.preventDefault();
    if (!editModalItem) return;
    setActionError('');
    setSaving(true);
    try {
      await sportsAPI.updateEquipment(editModalItem.id, {
        name: editForm.name.trim(),
        sport: parseInt(editForm.sport),
        total_quantity: parseInt(editForm.total_quantity),
        available_quantity: parseInt(editForm.available_quantity),
        condition: editForm.condition,
        storage_location: editForm.storage_location.trim(),
      });
      setEditModalItem(null);
      setActionSuccess(`Equipment "${editForm.name}" updated successfully!`);
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error(err);
      setActionError(err.response?.data?.available_quantity?.[0] || err.response?.data?.total_quantity?.[0] || 'Failed to update equipment.');
    } finally {
      setSaving(false);
    }
  };

  // Remove / Delete Equipment Item (Admin only)
  const handleDeleteEquipment = async (item) => {
    if (!window.confirm(`Are you sure you want to remove "${item.name}" from the equipment inventory?`)) {
      return;
    }
    setActionError('');
    try {
      await sportsAPI.deleteEquipment(item.id);
      setActionSuccess(`"${item.name}" was successfully removed from inventory.`);
      setTimeout(() => setActionSuccess(''), 4000);
      onRefresh();
    } catch (err) {
      console.error('Error deleting equipment:', err);
      setActionError(err.response?.data?.detail || err.response?.data?.error || 'Failed to remove equipment item.');
    }
  };

  // Filter equipment by dynamically loaded sport dropdown
  const filteredEquipment = equipment.filter((item) => {
    if (selectedSport === 'ALL') return true;
    return item.sport_name?.toLowerCase() === selectedSport.toLowerCase();
  });

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {/* Header & Role Action Buttons */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 16 }}>
        <div>
          <h2 style={{ fontSize: 24, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 10 }}>
            <Package color="var(--accent-primary)" size={26} /> Sports Equipment & Inventory Management
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 13, margin: '4px 0 0 0' }}>
            Multi-tier inventory tracking, sport category filtering, stock availability & hierarchical approvals
          </p>
        </div>

        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          {/* Coach Requirement Button */}
          {isCoach && (
            <button onClick={() => setShowCoachModal(true)} className="btn-primary" style={{ gap: 6 }}>
              <Send size={15} /> Tell Organization Equipment Needed
            </button>
          )}

          {/* Admin Add New Equipment */}
          {isAdmin && (
            <button onClick={() => setShowAdminAddModal(true)} className="btn-primary" style={{ gap: 6 }}>
              <Plus size={16} /> Add New Equipment Item
            </button>
          )}
        </div>
      </div>

      {/* Alert Banners */}
      {actionError && (
        <div style={{
          padding: '12px 16px',
          borderRadius: 10,
          backgroundColor: '#fee2e2',
          color: '#b91c1c',
          border: '1px solid #fca5a5',
          fontSize: 13,
          fontWeight: 700,
          display: 'flex',
          alignItems: 'center',
          gap: 8
        }}>
          <AlertCircle size={16} /> {actionError}
        </div>
      )}

      {actionSuccess && (
        <div style={{
          padding: '12px 16px',
          borderRadius: 10,
          backgroundColor: '#ecfdf5',
          color: '#065f46',
          border: '1px solid #a7f3d0',
          fontSize: 13,
          fontWeight: 700,
          display: 'flex',
          alignItems: 'center',
          gap: 8
        }}>
          <CheckCircle2 size={16} /> {actionSuccess}
        </div>
      )}

      {/* Dynamic Sport Category Filter Dropdown */}
      <div style={{
        background: 'var(--bg-card)',
        padding: '14px 18px',
        borderRadius: 14,
        border: '1.5px solid var(--border-color)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: 14,
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <Filter size={16} color="var(--accent-primary)" />
          <span style={{ fontSize: 13, fontWeight: 800, color: 'var(--text-primary)' }}>
            Filter Gear by Sport / Game:
          </span>
          <select
            value={selectedSport}
            onChange={(e) => setSelectedSport(e.target.value)}
            style={{
              padding: '6px 14px',
              borderRadius: 8,
              border: '1px solid var(--border-color)',
              backgroundColor: 'var(--bg-card-subtle)',
              fontSize: 13,
              fontWeight: 700,
              color: 'var(--text-primary)',
            }}
          >
            <option value="ALL">All Sports & Games ({equipment.length} items)</option>
            {sports.map((s) => (
              <option key={s.id} value={s.name}>{s.name}</option>
            ))}
          </select>
        </div>

        <div style={{ display: 'flex', gap: 16, fontSize: 12, fontWeight: 700 }}>
          <span style={{ display: 'flex', alignItems: 'center', gap: 6, color: '#059669' }}>
            <span style={{ width: 10, height: 10, borderRadius: '50%', backgroundColor: '#10b981' }} />
            In Stock: {equipment.filter(e => e.available_quantity > 0).length}
          </span>
          <span style={{ display: 'flex', alignItems: 'center', gap: 6, color: '#dc2626' }}>
            <span style={{ width: 10, height: 10, borderRadius: '50%', backgroundColor: '#ef4444' }} />
            Out of Stock / Missing: {equipment.filter(e => e.available_quantity === 0).length}
          </span>
        </div>
      </div>

      {/* Equipment Inventory Grid */}
      {filteredEquipment.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '40px 20px', color: 'var(--text-muted)' }}>
          <Package size={40} style={{ opacity: 0.4, marginBottom: 10 }} />
          <div style={{ fontSize: 15, fontWeight: 700 }}>No equipment cataloged for this category</div>
          <div style={{ fontSize: 12.5, marginTop: 4 }}>
            {isAdmin ? 'Click "Add New Equipment Item" to add gear for this sport.' : 'Administration has not yet cataloged equipment in this sport.'}
          </div>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 300px), 1fr))', gap: 18 }}>
          {filteredEquipment.map((item) => {
            const isOutOfStock = item.available_quantity === 0;
            const availPct = item.total_quantity > 0 ? Math.round((item.available_quantity / item.total_quantity) * 100) : 0;

            return (
              <div
                key={item.id}
                className="card"
                style={{
                  position: 'relative',
                  borderLeft: `4px solid ${isOutOfStock ? '#ef4444' : '#10b981'}`,
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 10 }}>
                  <div>
                    <span className="badge badge-upcoming" style={{ fontSize: 10.5, marginBottom: 4 }}>
                      {item.sport_name}
                    </span>
                    <h3 style={{ fontSize: 15, fontWeight: 800 }}>{item.name}</h3>
                  </div>

                  <span style={{
                    padding: '3px 8px',
                    borderRadius: 6,
                    fontSize: 10.5,
                    fontWeight: 800,
                    backgroundColor: isOutOfStock ? '#fee2e2' : '#dcfce7',
                    color: isOutOfStock ? '#b91c1c' : '#15803d',
                    border: `1px solid ${isOutOfStock ? '#fca5a5' : '#86efac'}`,
                  }}>
                    {isOutOfStock ? '❌ OUT OF STOCK' : '✔ IN STOCK'}
                  </span>
                </div>

                <div style={{ fontSize: 12, color: 'var(--text-muted)', marginBottom: 12 }}>
                  📍 Storage: <strong>{item.storage_location}</strong> • Condition: <strong>{item.condition}</strong>
                </div>

                {/* Inventory level bar */}
                <div style={{ marginBottom: 14 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, fontWeight: 700, marginBottom: 4 }}>
                    <span>Available Stock</span>
                    <span style={{ fontFamily: 'var(--font-mono)' }}>
                      {item.available_quantity} / {item.total_quantity}
                    </span>
                  </div>
                  <div style={{ width: '100%', height: 6, backgroundColor: 'var(--bg-card-subtle)', borderRadius: 3, overflow: 'hidden' }}>
                    <div
                      style={{
                        width: `${availPct}%`,
                        height: '100%',
                        background: availPct > 40 ? 'linear-gradient(90deg, #10b981, #059669)' : 'linear-gradient(90deg, #ef4444, #dc2626)',
                        borderRadius: 3
                      }}
                    />
                  </div>
                </div>

                {/* Admin Quick Stock Controls */}
                {isAdmin && (
                  <div style={{
                    borderTop: '1px solid var(--border-color)',
                    paddingTop: 10,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'space-between',
                    gap: 8,
                    flexWrap: 'wrap'
                  }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                      <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--text-muted)' }}>Stock:</span>
                      <button
                        onClick={() => handleAdjustStock(item, -1)}
                        disabled={item.available_quantity <= 0}
                        style={{ width: 24, height: 24, borderRadius: 4, border: '1px solid var(--border-color)', background: 'var(--bg-card-subtle)', cursor: 'pointer', fontWeight: 800 }}
                        title="Deduct 1"
                      >
                        -
                      </button>
                      <span style={{ fontSize: 12, fontWeight: 800, minWidth: 20, textAlign: 'center' }}>
                        {item.available_quantity}
                      </span>
                      <button
                        onClick={() => handleAdjustStock(item, 1)}
                        style={{ width: 24, height: 24, borderRadius: 4, border: '1px solid var(--border-color)', background: 'var(--bg-card-subtle)', cursor: 'pointer', fontWeight: 800 }}
                        title="Add 1"
                      >
                        +
                      </button>
                    </div>

                    <div style={{ display: 'flex', gap: 6 }}>
                      <button
                        onClick={() => handleOpenEdit(item)}
                        style={{
                          fontSize: 11,
                          padding: '4px 8px',
                          borderRadius: 6,
                          border: '1px solid var(--border-color)',
                          backgroundColor: 'var(--bg-card-subtle)',
                          cursor: 'pointer',
                          display: 'flex',
                          alignItems: 'center',
                          gap: 4
                        }}
                        title="Edit Item Details"
                      >
                        <Edit2 size={12} /> Edit
                      </button>

                      <button
                        onClick={() => handleToggleStock(item)}
                        style={{
                          fontSize: 11,
                          padding: '4px 8px',
                          borderRadius: 6,
                          border: '1px solid var(--border-color)',
                          backgroundColor: isOutOfStock ? '#ecfdf5' : '#fef2f2',
                          color: isOutOfStock ? '#047857' : '#b91c1c',
                          fontWeight: 700,
                          cursor: 'pointer',
                        }}
                      >
                        {isOutOfStock ? 'In Stock' : 'Out of Stock'}
                      </button>

                      <button
                        onClick={() => handleDeleteEquipment(item)}
                        style={{
                          fontSize: 11,
                          padding: '4px 8px',
                          borderRadius: 6,
                          border: '1px solid #fecaca',
                          backgroundColor: '#fef2f2',
                          color: '#b91c1c',
                          fontWeight: 700,
                          cursor: 'pointer',
                          display: 'flex',
                          alignItems: 'center',
                          gap: 4
                        }}
                        title="Remove equipment"
                      >
                        <Trash2 size={12} /> Remove
                      </button>
                    </div>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}

      {/* Equipment Requests / Hierarchical Approval Table (Non-Player View) */}
      {!isPlayer && (
        <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
          <div style={{
            padding: '16px 20px',
            borderBottom: '1px solid var(--border-color)',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            flexWrap: 'wrap',
            gap: 10,
          }}>
            <div>
              <div style={{ fontWeight: 800, fontSize: 15 }}>
                Equipment Requirement Approvals & Forwarding Queue
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
                Lifecycle: Coach tells Organization ➔ Organization forwards to Admin ➔ Admin approves or denies
              </div>
            </div>

            <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--text-muted)' }}>
              {issues.length} Total Requests
            </span>
          </div>

          <div className="table-responsive" style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13.5 }}>
              <thead>
                <tr style={{ backgroundColor: 'var(--bg-card-subtle)', borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)', fontSize: 12, textTransform: 'uppercase' }}>
                  <th style={{ padding: '12px 20px' }}>Equipment & Note</th>
                  <th style={{ padding: '12px 16px' }}>Requested By</th>
                  <th style={{ padding: '12px 16px' }}>Organization</th>
                  <th style={{ padding: '12px 16px' }}>Qty</th>
                  <th style={{ padding: '12px 16px' }}>Expected Return</th>
                  <th style={{ padding: '12px 16px' }}>Status</th>
                  <th style={{ padding: '12px 20px', textAlign: 'center' }}>Role Action</th>
                </tr>
              </thead>
              <tbody>
                {issues.length === 0 ? (
                  <tr>
                    <td colSpan={7} style={{ padding: '30px 20px', textAlign: 'center', color: 'var(--text-muted)' }}>
                      No active equipment requirements or issue requests found.
                    </td>
                  </tr>
                ) : (
                  issues.map((iss) => {
                    const isPendingOrg = iss.status === 'PENDING_ORG';
                    const isPendingAdmin = iss.status === 'PENDING_ADMIN' || iss.status === 'PENDING';
                    const isApproved = iss.status === 'APPROVED';
                    const isReturned = iss.status === 'RETURNED';
                    const isRejected = iss.status === 'REJECTED';

                    return (
                      <tr key={iss.id} style={{ borderBottom: '1px solid var(--border-color)' }}>
                        <td style={{ padding: '14px 20px' }}>
                          <div style={{ fontWeight: 700 }}>{iss.equipment_name}</div>
                          <div style={{ fontSize: 11.5, color: 'var(--text-secondary)', marginTop: 2 }}>
                            {iss.remarks || 'Standard requirement'}
                          </div>
                          {iss.admin_remarks && (
                            <div style={{ fontSize: 11, color: isRejected ? '#dc2626' : '#2563eb', marginTop: 2, fontWeight: 600 }}>
                              Decision Note: {iss.admin_remarks}
                            </div>
                          )}
                        </td>
                        <td style={{ padding: '14px 16px', fontWeight: 600 }}>
                          {iss.requested_by_name || 'Coach'}
                        </td>
                        <td style={{ padding: '14px 16px', color: 'var(--text-secondary)', fontSize: 12.5 }}>
                          {iss.organization_name || 'General / Unassigned'}
                        </td>
                        <td style={{ padding: '14px 16px', fontFamily: 'var(--font-mono)', fontWeight: 800 }}>
                          x{iss.quantity}
                        </td>
                        <td style={{ padding: '14px 16px', color: 'var(--text-secondary)' }}>
                          📅 {iss.expected_return}
                          {iss.returned_date && (
                            <div style={{ fontSize: 11, color: '#059669', fontWeight: 700 }}>
                              ✔ Ret: {iss.returned_date}
                            </div>
                          )}
                        </td>
                        <td style={{ padding: '14px 16px' }}>
                          <span className={`badge ${isApproved ? 'badge-completed' : isReturned ? 'badge-primary' : isRejected ? 'badge-live' : isPendingAdmin ? 'badge-upcoming' : 'badge-warning'}`}>
                            {isPendingOrg ? 'Pending Org Review' : isPendingAdmin ? 'Pending Admin Approval' : isApproved ? 'Issued / In Use' : isReturned ? 'Returned' : 'Rejected'}
                          </span>
                        </td>
                        <td style={{ padding: '14px 20px', textAlign: 'center' }}>
                          {/* Organization Action: Forward to Admin */}
                          {isOrg && isPendingOrg && (
                            <button
                              onClick={() => handleForwardToAdmin(iss.id)}
                              className="btn-primary"
                              style={{ fontSize: 11, padding: '5px 10px', gap: 4 }}
                              title="Forward coach requirement to Admin"
                            >
                              <Building2 size={13} /> Forward to Admin
                            </button>
                          )}

                          {/* Admin Action: Approve or Deny */}
                          {isAdmin && isPendingAdmin && (
                            <div style={{ display: 'inline-flex', gap: 6 }}>
                              <button
                                onClick={() => handleApprove(iss.id)}
                                className="btn-success"
                                style={{ padding: '5px 10px', fontSize: 11 }}
                                title="Approve & Allocate Stock"
                              >
                                <Check size={14} /> Approve
                              </button>
                              <button
                                onClick={() => setDenyModalIssue(iss)}
                                className="btn-danger"
                                style={{ padding: '5px 10px', fontSize: 11 }}
                                title="Deny / Reject Request with Reason"
                              >
                                <X size={14} /> Deny
                              </button>
                            </div>
                          )}

                          {/* Admin Action: Mark returned */}
                          {isAdmin && isApproved && (
                            <button
                              onClick={() => handleMarkReturned(iss.id)}
                              className="btn-secondary"
                              style={{ padding: '5px 10px', fontSize: 11, gap: 4 }}
                            >
                              <RotateCcw size={13} /> Mark Returned
                            </button>
                          )}

                          {/* Coach View (Read-Only Status Tracker) */}
                          {isCoach && (
                            <span style={{ fontSize: 11.5, color: 'var(--text-muted)', fontWeight: 600 }}>
                              {isPendingOrg ? 'Under Org Review' : isPendingAdmin ? 'Awaiting Admin' : isApproved ? 'Ready / In Use' : isReturned ? 'Returned' : 'Denied'}
                            </span>
                          )}
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Modal: Coach tells Organization what equipment is needed */}
      {showCoachModal && (
        <div className="modal-overlay" onClick={() => setShowCoachModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 460 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Send size={18} color="var(--accent-primary)" />
                Submit Equipment Requirement to Organization
              </h3>
              <button onClick={() => setShowCoachModal(false)}><X size={20} /></button>
            </div>

            <p style={{ fontSize: 12.5, color: 'var(--text-secondary)', marginBottom: 16 }}>
              Select the sport and equipment needed for your squad. The Organization coordinator will review and forward it to Sports Administration for stock release.
            </p>

            <form onSubmit={handleCoachSubmitRequirement} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Sport / Game</label>
                <select
                  value={coachForm.sportId}
                  onChange={(e) => setCoachForm({ ...coachForm, sportId: e.target.value })}
                  style={{ width: '100%' }}
                >
                  {sports.map((sp) => (
                    <option key={sp.id} value={sp.id}>{sp.name}</option>
                  ))}
                </select>
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Required Equipment Item</label>
                {coachSportEquipment.length === 0 ? (
                  <div style={{ padding: '8px 12px', borderRadius: 8, background: 'var(--bg-card-subtle)', color: '#dc2626', fontSize: 12, fontWeight: 600 }}>
                    No cataloged equipment currently stored for this sport.
                  </div>
                ) : (
                  <select
                    value={coachForm.equipmentId}
                    onChange={(e) => setCoachForm({ ...coachForm, equipmentId: e.target.value })}
                    style={{ width: '100%' }}
                    required
                  >
                    {coachSportEquipment.map((eq) => (
                      <option key={eq.id} value={eq.id}>
                        {eq.name} (Available: {eq.available_quantity}/{eq.total_quantity})
                      </option>
                    ))}
                  </select>
                )}
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Quantity Needed</label>
                  <input
                    type="number"
                    min="1"
                    max="50"
                    required
                    value={coachForm.quantity}
                    onChange={(e) => setCoachForm({ ...coachForm, quantity: parseInt(e.target.value) || 1 })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Urgency Level</label>
                  <select
                    value={coachForm.urgency}
                    onChange={(e) => setCoachForm({ ...coachForm, urgency: e.target.value })}
                    style={{ width: '100%' }}
                  >
                    <option value="HIGH">High (Upcoming Tournament)</option>
                    <option value="MEDIUM">Medium (Scheduled Practice)</option>
                    <option value="LOW">Low (Regular Drill)</option>
                  </select>
                </div>
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Expected Return Date</label>
                <input
                  type="date"
                  required
                  min={new Date().toISOString().split('T')[0]}
                  value={coachForm.expectedReturn}
                  onChange={(e) => setCoachForm({ ...coachForm, expectedReturn: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Purpose & Squad Details</label>
                <textarea
                  rows={3}
                  required
                  placeholder="Explain requirement details for the team..."
                  value={coachForm.note}
                  onChange={(e) => setCoachForm({ ...coachForm, note: e.target.value })}
                  style={{ width: '100%', fontFamily: 'inherit' }}
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                <button type="button" onClick={() => setShowCoachModal(false)} className="btn-secondary">Cancel</button>
                <button type="submit" disabled={saving || coachSportEquipment.length === 0} className="btn-primary">
                  <Check size={16} /> {saving ? 'Submitting...' : 'Send to Organization'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Modal: Admin Deny Equipment Request with Reason */}
      {denyModalIssue && (
        <div className="modal-overlay" onClick={() => setDenyModalIssue(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 420 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, color: '#ef4444', display: 'flex', alignItems: 'center', gap: 8 }}>
                <X size={18} /> Deny Equipment Request
              </h3>
              <button onClick={() => setDenyModalIssue(null)}><X size={20} /></button>
            </div>

            <p style={{ fontSize: 13, color: 'var(--text-secondary)', marginBottom: 14 }}>
              Provide the denial reason for <strong>{denyModalIssue.equipment_name}</strong> (Qty: {denyModalIssue.quantity}). This explanation will be logged and visible to the Organization and Coach.
            </p>

            <form onSubmit={handleDenySubmit} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Denial Reason / Remarks</label>
                <textarea
                  rows={3}
                  required
                  placeholder="e.g. Stock reserved for upcoming State Championship; request alternate gear."
                  value={denyReason}
                  onChange={(e) => setDenyReason(e.target.value)}
                  style={{ width: '100%', fontFamily: 'inherit' }}
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 6 }}>
                <button type="button" onClick={() => setDenyModalIssue(null)} className="btn-secondary">Cancel</button>
                <button type="submit" className="btn-danger">
                  Confirm Denial
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Modal: Admin Add New Item */}
      {showAdminAddModal && (
        <div className="modal-overlay" onClick={() => setShowAdminAddModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 440 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Plus size={18} color="var(--accent-primary)" /> Add New Equipment Item
              </h3>
              <button onClick={() => setShowAdminAddModal(false)}><X size={20} /></button>
            </div>

            <form onSubmit={handleCreateNewItem} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Equipment Name</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Yonex Nanoray 10F Badminton Racquet"
                  value={newItemForm.name}
                  onChange={(e) => setNewItemForm({ ...newItemForm, name: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Sport / Game</label>
                <select
                  value={newItemForm.sport}
                  onChange={(e) => setNewItemForm({ ...newItemForm, sport: parseInt(e.target.value) })}
                  style={{ width: '100%' }}
                >
                  {sports.map((sp) => (
                    <option key={sp.id} value={sp.id}>{sp.name}</option>
                  ))}
                </select>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Total Quantity</label>
                  <input
                    type="number"
                    min="1"
                    required
                    value={newItemForm.total_quantity}
                    onChange={(e) => {
                      const val = parseInt(e.target.value) || 1;
                      setNewItemForm({ ...newItemForm, total_quantity: val, available_quantity: val });
                    }}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Condition</label>
                  <select
                    value={newItemForm.condition}
                    onChange={(e) => setNewItemForm({ ...newItemForm, condition: e.target.value })}
                    style={{ width: '100%' }}
                  >
                    <option value="EXCELLENT">Excellent (Brand New)</option>
                    <option value="GOOD">Good</option>
                    <option value="FAIR">Fair</option>
                    <option value="DAMAGED">Needs Repair</option>
                  </select>
                </div>
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Storage Location</label>
                <input
                  type="text"
                  required
                  value={newItemForm.storage_location}
                  onChange={(e) => setNewItemForm({ ...newItemForm, storage_location: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                <button type="button" onClick={() => setShowAdminAddModal(false)} className="btn-secondary">Cancel</button>
                <button type="submit" disabled={saving} className="btn-primary">
                  <Check size={16} /> {saving ? 'Adding...' : 'Add Equipment to Inventory'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Modal: Admin Edit Item */}
      {editModalItem && (
        <div className="modal-overlay" onClick={() => setEditModalItem(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()} style={{ maxWidth: 440 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18 }}>
              <h3 style={{ fontSize: 18, fontWeight: 800, display: 'flex', alignItems: 'center', gap: 8 }}>
                <Edit2 size={18} color="var(--accent-primary)" /> Edit Equipment Details
              </h3>
              <button onClick={() => setEditModalItem(null)}><X size={20} /></button>
            </div>

            <form onSubmit={handleSaveEdit} style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Equipment Name</label>
                <input
                  type="text"
                  required
                  value={editForm.name}
                  onChange={(e) => setEditForm({ ...editForm, name: e.target.value })}
                  style={{ width: '100%' }}
                />
              </div>

              <div>
                <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Sport / Game</label>
                <select
                  value={editForm.sport}
                  onChange={(e) => setEditForm({ ...editForm, sport: parseInt(e.target.value) })}
                  style={{ width: '100%' }}
                >
                  {sports.map((sp) => (
                    <option key={sp.id} value={sp.id}>{sp.name}</option>
                  ))}
                </select>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Total Quantity</label>
                  <input
                    type="number"
                    min="1"
                    required
                    value={editForm.total_quantity}
                    onChange={(e) => setEditForm({ ...editForm, total_quantity: parseInt(e.target.value) || 1 })}
                    style={{ width: '100%' }}
                  />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Available Quantity</label>
                  <input
                    type="number"
                    min="0"
                    max={editForm.total_quantity}
                    required
                    value={editForm.available_quantity}
                    onChange={(e) => setEditForm({ ...editForm, available_quantity: parseInt(e.target.value) || 0 })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Condition</label>
                  <select
                    value={editForm.condition}
                    onChange={(e) => setEditForm({ ...editForm, condition: e.target.value })}
                    style={{ width: '100%' }}
                  >
                    <option value="EXCELLENT">Excellent</option>
                    <option value="GOOD">Good</option>
                    <option value="FAIR">Fair</option>
                    <option value="DAMAGED">Needs Repair</option>
                  </select>
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-muted)' }}>Storage Location</label>
                  <input
                    type="text"
                    required
                    value={editForm.storage_location}
                    onChange={(e) => setEditForm({ ...editForm, storage_location: e.target.value })}
                    style={{ width: '100%' }}
                  />
                </div>
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                <button type="button" onClick={() => setEditModalItem(null)} className="btn-secondary">Cancel</button>
                <button type="submit" disabled={saving} className="btn-primary">
                  <Check size={16} /> {saving ? 'Saving...' : 'Save Changes'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
