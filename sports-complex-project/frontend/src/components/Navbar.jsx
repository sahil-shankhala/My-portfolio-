import React, { useState, useRef, useEffect, useMemo } from 'react';
import {
  Trophy, Moon, Sun, Bell, User, LogOut, Search, Check, Sparkles, X, Smartphone,
  Building2, UserCheck, Shield, Lock, Award
} from 'lucide-react';
import { sportsAPI } from '../api';
import { handleImageFallback } from '../imageHelper';

export default function Navbar({
  user,
  darkMode,
  setDarkMode,
  unreadCount,
  players = [],
  organizations = [],
  coachHistories = [],
  onOpenNotifications,
  onOpenLogin,
  onLogout,
  onSelectPlayerProfile,
  onToggleMobileApp,
  onNavigateTab,
  onSelectCandidate,
}) {
  const [searchQuery, setSearchQuery] = useState('');
  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [liveResults, setLiveResults] = useState([]);
  const searchRef = useRef(null);

  // Transform actual database records (Players, Coaches, Organizations) into searchable items
  const dbDirectory = useMemo(() => {
    const list = [];

    // 1. Real Database Players
    (players || []).forEach(p => {
      const u = p.user_info || {};
      const full_name = p.full_name || u.full_name || `${u.first_name || ''} ${u.last_name || ''}`.trim() || u.username || 'Athlete';
      const initials = full_name.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase() || 'PL';
      list.push({
        type: 'PLAYER',
        id: p.id,
        user_id: u.id || p.user,
        username: u.username || '',
        name: full_name,
        role: 'PLAYER',
        sport: p.sport_name || 'Cricket',
        position: p.position || 'Player',
        team_name: p.team_name || 'University Squad',
        jersey: p.jersey_number,
        matchesPlayed: p.matches_played ?? 0,
        matches_played: p.matches_played ?? 0,
        runsOrGoals: p.runs_or_goals ?? 0,
        runs_or_goals: p.runs_or_goals ?? 0,
        wickets_or_assists: p.wickets_or_assists ?? 0,
        win_rate: p.win_rate ? `${p.win_rate}%` : '75%',
        fitness_score: p.fitness_score ?? 90,
        blood_group: p.blood_group || 'O+',
        height_cm: p.height_cm || 175,
        weight_kg: p.weight_kg ? Number(p.weight_kg) : 68,
        achievements: p.achievements || '',
        avatar: u.avatar_url || '',
        initials: initials,
        tag: `#${p.jersey_number || 10} ${p.position || 'Player'} (${p.matches_played ?? 0} Matches Played)`
      });
    });

    // 2. Real Database Coaches
    (coachHistories || []).forEach(ch => {
      const cname = ch.coach_name || 'Head Coach';
      const initials = cname.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase() || 'CH';
      list.push({
        type: 'COACH',
        id: ch.id,
        coach_user_id: ch.coach,
        user_id: ch.coach,
        username: ch.coach_username || '',
        name: cname,
        role: 'COACH',
        sport: ch.specialization || 'Athletics & Games',
        specialization: ch.specialization || '',
        experienceYears: ch.experience_years ?? 5,
        experience_years: ch.experience_years ?? 5,
        teamsLedCount: ch.teams_led_count ?? 3,
        teams_led_count: ch.teams_led_count ?? 3,
        winnersCount: ch.winners_count ?? 2,
        winners_count: ch.winners_count ?? 2,
        winPercentage: ch.win_percentage ? Number(ch.win_percentage) : 75.0,
        win_percentage: ch.win_percentage ? Number(ch.win_percentage) : 75.0,
        reviews: ch.reviews_data || [],
        avatar: ch.avatar_url || '',
        initials: initials,
        tag: `Head Coach (${ch.experience_years ?? 5} Yrs • ${ch.winners_count ?? 2} Titles)`
      });
    });

    // 3. Real Database Organizations
    (organizations || []).forEach(org => {
      const initials = org.name.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase() || 'OG';
      const coach_name = org.selected_coach_name || 'None Appointed';
      list.push({
        type: 'ORGANIZATION',
        id: org.id,
        name: org.name,
        role: 'ORGANIZATION',
        sport: org.sport_name || 'Collegiate Multi-Sports',
        coordinatorName: org.coordinator_name || org.coordinator_name_display || 'Sports Coordinator',
        city: org.city || 'Ahmedabad',
        email: org.email || '',
        phone: org.phone || '',
        selectedCoach: coach_name,
        selected_coach_name: coach_name,
        activeTournaments: org.active_tournaments_count ?? 2,
        active_tournaments_count: org.active_tournaments_count ?? 2,
        avatar: '',
        initials: initials,
        tag: `${org.city || 'Campus'} • ${org.active_tournaments_count ?? 2} Active Leagues`
      });
    });

    return list;
  }, [players, organizations, coachHistories]);

  // Query backend search API on input change
  useEffect(() => {
    if (!searchQuery.trim()) {
      setLiveResults([]);
      return;
    }
    const t = setTimeout(() => {
      sportsAPI.search(searchQuery.trim())
        .then(res => {
          if (Array.isArray(res.data)) {
            setLiveResults(res.data);
          }
        })
        .catch(() => {});
    }, 200);
    return () => clearTimeout(t);
  }, [searchQuery]);

  // Resolve search results from live API or database records
  const searchResults = useMemo(() => {
    if (liveResults.length > 0) return liveResults;
    if (!searchQuery.trim()) return dbDirectory.slice(0, 10);
    const q = searchQuery.toLowerCase();
    return dbDirectory.filter(item =>
      item.name.toLowerCase().includes(q) ||
      item.role.toLowerCase().includes(q) ||
      (item.sport && item.sport.toLowerCase().includes(q)) ||
      (item.tag && item.tag.toLowerCase().includes(q)) ||
      (item.position && item.position.toLowerCase().includes(q)) ||
      (item.city && item.city.toLowerCase().includes(q))
    );
  }, [liveResults, searchQuery, dbDirectory]);

  useEffect(() => {
    function handleClickOutside(e) {
      if (searchRef.current && !searchRef.current.contains(e.target)) {
        setIsSearchOpen(false);
      }
    }
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleSelectItem = (item) => {
    setIsSearchOpen(false);
    setSearchQuery('');
    if (onSelectCandidate) {
      onSelectCandidate(item);
    }
  };

  return (
    <header className="header-bar">
      <div className="header-inner">
        {/* Brand - Clean Classic Sports Complex Layout */}
        <div className="brand-section" style={{ flexShrink: 0 }}>
          <div className="brand-logo">
            <Trophy size={22} color="#ffffff" />
          </div>
          <div className="brand-text">
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
              <h1>SPORTS COMPLEX MANAGEMENT</h1>
              {user && (
                <span
                  className={`badge ${user.role === 'ADMIN' ? 'badge-live' : user.role === 'COACH' ? 'badge-completed' : user.role === 'ORGANIZER' || user.role === 'ORGANIZATION' ? 'badge-warning' : 'badge-upcoming'}`}
                  style={{ fontSize: 10, padding: '2px 8px' }}
                >
                  {user.role}
                </span>
              )}
            </div>
            <p>Athletic Administration & Sports Facility Portal</p>
          </div>
        </div>

        {/* Center: Search Candidate (Opens Full Details Page) */}
        <div ref={searchRef} className="navbar-search-container" style={{ position: 'relative', flex: '0 1 300px', maxWidth: 340, minWidth: 180, margin: '0 8px' }}>
          <div style={{ position: 'relative', display: 'flex', alignItems: 'center' }}>
            <Search size={15} style={{ position: 'absolute', left: 12, color: 'var(--text-muted)' }} />
            <input
              type="text"
              placeholder="🔍 Search athlete, coach, or organization..."
              value={searchQuery}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setIsSearchOpen(true);
              }}
              onFocus={() => setIsSearchOpen(true)}
              style={{
                width: '100%',
                paddingLeft: 34,
                paddingRight: searchQuery ? 30 : 12,
                fontSize: 12.5,
                borderRadius: 20,
                backgroundColor: 'var(--bg-card-subtle)',
                border: '1px solid var(--border-color)',
                color: 'var(--text-primary)',
              }}
            />
            {searchQuery && (
              <button
                onClick={() => { setSearchQuery(''); setIsSearchOpen(false); }}
                style={{ position: 'absolute', right: 8, color: 'var(--text-muted)', background: 'transparent', border: 'none', cursor: 'pointer' }}
              >
                <X size={14} />
              </button>
            )}
          </div>

          {/* Search Dropdown Popover */}
          {isSearchOpen && (
            <div style={{
              position: 'absolute',
              top: '100%',
              left: 0,
              right: 0,
              marginTop: 6,
              backgroundColor: 'var(--bg-card)',
              border: '1px solid var(--border-color)',
              borderRadius: 14,
              boxShadow: 'var(--shadow-lg)',
              zIndex: 100,
              maxHeight: 340,
              overflowY: 'auto',
              padding: 6,
            }}>
              <div style={{ padding: '6px 10px', fontSize: 10.5, fontWeight: 800, color: 'var(--text-muted)', textTransform: 'uppercase', borderBottom: '1px solid var(--border-color)' }}>
                Select Candidate to Open Full Details Page
              </div>

              {searchResults.length > 0 ? (
                searchResults.map((item) => {
                  const isPlayer = item.type === 'PLAYER';
                  const isCoach = item.type === 'COACH';
                  const isOrg = item.type === 'ORGANIZATION';

                  return (
                    <div
                      key={`${item.type}-${item.id || item.username}`}
                      onClick={() => handleSelectItem(item)}
                      style={{
                        padding: '8px 10px',
                        borderRadius: 8,
                        cursor: 'pointer',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'space-between',
                        gap: 10,
                        transition: 'background 0.15s ease',
                      }}
                      onMouseEnter={(e) => e.currentTarget.style.backgroundColor = 'var(--bg-card-hover)'}
                      onMouseLeave={(e) => e.currentTarget.style.backgroundColor = 'transparent'}
                    >
                      <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                        <img
                          src={item.avatar}
                          alt={item.name}
                          onError={(e) => handleImageFallback(e, item.role.toLowerCase(), item.initials)}
                          style={{
                            width: 34,
                            height: 34,
                            borderRadius: isOrg ? 6 : '50%',
                            objectFit: 'cover',
                            border: '1.5px solid var(--accent-primary)',
                          }}
                        />
                        <div>
                          <div style={{ fontSize: 13, fontWeight: 700, color: 'var(--text-primary)' }}>
                            {item.name} {item.jersey && <span style={{ fontSize: 10, color: 'var(--accent-primary)', fontWeight: 800 }}>#{item.jersey}</span>}
                          </div>
                          <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                            {item.sport} • {item.tag}
                          </div>
                        </div>
                      </div>

                      <span
                        className={`badge ${isOrg ? 'badge-warning' : isCoach ? 'badge-completed' : 'badge-upcoming'}`}
                        style={{ fontSize: 10 }}
                      >
                        {item.role}
                      </span>
                    </div>
                  );
                })
              ) : (
                <div style={{ padding: '16px 12px', textAlign: 'center', fontSize: 12, color: 'var(--text-muted)' }}>
                  No candidate found matching "{searchQuery}"
                </div>
              )}
            </div>
          )}
        </div>

        {/* Right Actions Bar (Right Settle / Right Aligned) */}
        <div
          className="navbar-actions-bar"
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: 10,
            marginLeft: 'auto',
            justifyContent: 'flex-end',
            flexShrink: 0
          }}
        >
          {/* Mobile Phone QR & App Toggle Button */}
          <button
            onClick={onToggleMobileApp}
            className="btn-secondary"
            style={{ padding: '6px 10px', fontSize: 11.5, gap: 5, borderRadius: 10, borderColor: 'var(--accent-primary)', flexShrink: 0 }}
            title="Click once to view/toggle Mobile App & QR Code"
          >
            <Smartphone size={15} color="var(--accent-primary)" />
            <span style={{ fontWeight: 700 }}><span className="navbar-mobile-btn-label">Mobile </span>App</span>
          </button>

          {/* Theme Toggle (Dark / Light Mode) */}
          <button
            onClick={() => setDarkMode(!darkMode)}
            className="btn-secondary"
            style={{ width: 34, height: 34, padding: 0, justifyContent: 'center', borderRadius: 10, flexShrink: 0 }}
            title={darkMode ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
          >
            {darkMode ? <Sun size={16} color="#f59e0b" /> : <Moon size={16} color="#3b82f6" />}
          </button>

          {/* Notifications Button */}
          {user && (
            <button
              onClick={onOpenNotifications}
              className="btn-secondary"
              style={{ position: 'relative', width: 34, height: 34, padding: 0, justifyContent: 'center', borderRadius: 10, flexShrink: 0 }}
              title="Notifications"
            >
              <Bell size={16} />
              {unreadCount > 0 && (
                <span style={{
                  position: 'absolute',
                  top: -3,
                  right: -3,
                  backgroundColor: '#ef4444',
                  color: '#ffffff',
                  fontSize: 9.5,
                  fontWeight: 900,
                  width: 16,
                  height: 16,
                  borderRadius: '50%',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                }}>
                  {unreadCount}
                </span>
              )}
            </button>
          )}

          {/* User profile / Logout / Login */}
          {user ? (
            <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexShrink: 0 }}>
              <img
                src={user.avatar_url || 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=crop&w=150&q=80'}
                alt=""
                onError={(e) => handleImageFallback(e, user.role?.toLowerCase() || 'athlete', user.username?.substring(0, 2).toUpperCase())}
                style={{ width: 32, height: 32, borderRadius: '50%', objectFit: 'cover', border: '2px solid var(--accent-primary)', flexShrink: 0 }}
              />
              <div className="navbar-user-info" style={{ display: 'flex', flexDirection: 'column', textAlign: 'left' }}>
                <span className="navbar-user-name" style={{ fontSize: 12, fontWeight: 800, lineHeight: 1.2 }}>{user.full_name}</span>
                <span style={{ fontSize: 9, fontWeight: 700, color: 'var(--accent-primary)', textTransform: 'uppercase' }}>
                  {user.role}
                </span>
              </div>
              <button
                onClick={onLogout}
                className="btn-secondary"
                style={{ padding: '5px 7px', fontSize: 11, flexShrink: 0 }}
                title="Sign out"
              >
                <LogOut size={13} />
              </button>
            </div>
          ) : (
            <button onClick={onOpenLogin} className="btn-primary" style={{ padding: '6px 12px', fontSize: 12, flexShrink: 0 }}>
              <User size={14} /> Sign In
            </button>
          )}
        </div>
      </div>
    </header>
  );
}
