import React, { useState, useEffect, useRef } from 'react';
import Navbar from './components/Navbar';
import DashboardView from './components/DashboardView';
import ScoreboardView from './components/ScoreboardView';
import PlayersView from './components/PlayersView';
import TournamentsView from './components/TournamentsView';
import TeamsView from './components/TeamsView';
import AttendanceView from './components/AttendanceView';
import GroundBookingsView from './components/GroundBookingsView';
import EquipmentView from './components/EquipmentView';
import CertificatesView from './components/CertificatesView';
import NotificationsView from './components/NotificationsView';
import AddCandidateView from './components/AddCandidateView';
import FeedbackView from './components/FeedbackView';
import MobileAppSection from './components/MobileAppSection';
import LoginModal from './components/LoginModal';
import OrganizationsView from './components/OrganizationsView';
import ManageCoachesView from './components/ManageCoachesView';
import PlayerTestReportsView from './components/PlayerTestReportsView';
import CandidateDetailPage from './components/CandidateDetailPage';
import { sportsAPI, authAPI } from './api';

import {
  LayoutDashboard, Radio, Users, Trophy, Shield,
  CalendarCheck, MapPin, Package, Award, Bell, UserPlus, MessageSquare,
  Building2, UserCheck, Activity, Lock, LogIn, ChevronLeft, ChevronRight
} from 'lucide-react';

export default function App() {
  const [darkMode, setDarkMode] = useState(true);
  const [activeTab, setActiveTab] = useState('scores');
  const [selectedCandidate, setSelectedCandidate] = useState(null);
  const [previousTab, setPreviousTab] = useState('scores');
  const [loginModalOpen, setLoginModalOpen] = useState(false);
  const [mobileAppOpen, setMobileAppOpen] = useState(false);
  const navScrollRef = useRef(null);

  const scrollNav = (direction) => {
    if (navScrollRef.current) {
      const scrollAmount = direction === 'left' ? -220 : 220;
      navScrollRef.current.scrollBy({ left: scrollAmount, behavior: 'smooth' });
    }
  };

  const handleNavWheel = (e) => {
    if (navScrollRef.current && e.deltaY !== 0) {
      e.preventDefault();
      navScrollRef.current.scrollLeft += e.deltaY;
    }
  };

  useEffect(() => {
    if (navScrollRef.current) {
      const activeEl = navScrollRef.current.querySelector('.nav-tab.active');
      if (activeEl) {
        activeEl.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
      }
    }
  }, [activeTab]);

  const handleSelectCandidate = (candidate) => {
    setPreviousTab(activeTab);
    setSelectedCandidate(candidate);
    setActiveTab('candidate-detail');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // User state - strictly unauthenticated on fresh load, verified against backend /auth/me/
  const [user, setUser] = useState(null);
  const [authChecking, setAuthChecking] = useState(true);

  // Authenticate session strictly against backend current-user API
  useEffect(() => {
    const verifySession = async () => {
      const token = localStorage.getItem('sports_token');
      if (!token) {
        localStorage.removeItem('sports_user');
        setUser(null);
        setAuthChecking(false);
        return;
      }
      try {
        const res = await authAPI.getCurrentUser();
        if (res.data?.is_authenticated && res.data?.user) {
          setUser(res.data.user);
          localStorage.setItem('sports_user', JSON.stringify(res.data.user));
        } else {
          localStorage.removeItem('sports_token');
          localStorage.removeItem('sports_refresh');
          localStorage.removeItem('sports_user');
          setUser(null);
        }
      } catch (err) {
        localStorage.removeItem('sports_token');
        localStorage.removeItem('sports_refresh');
        localStorage.removeItem('sports_user');
        setUser(null);
      } finally {
        setAuthChecking(false);
      }
    };

    verifySession();

    const handleAuthLogout = () => {
      setUser(null);
      setActiveTab('scores');
    };
    window.addEventListener('sports_auth_logout', handleAuthLogout);
    return () => window.removeEventListener('sports_auth_logout', handleAuthLogout);
  }, []);

  // Data states
  const [stats, setStats] = useState(null);
  const [sports, setSports] = useState([]);
  const [teams, setTeams] = useState([]);
  const [players, setPlayers] = useState([]);
  const [tournaments, setTournaments] = useState([]);
  const [matches, setMatches] = useState([]);
  const [bookings, setBookings] = useState([]);
  const [equipment, setEquipment] = useState([]);
  const [issues, setIssues] = useState([]);
  const [certificates, setCertificates] = useState([]);
  const [notifications, setNotifications] = useState([]);
  const [organizations, setOrganizations] = useState([]);
  const [coachHistories, setCoachHistories] = useState([]);
  const [testReports, setTestReports] = useState([]);
  const [loading, setLoading] = useState(true);

  // Apply dark mode class to html element
  useEffect(() => {
    if (darkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, [darkMode]);

  // Load all backend data
  const loadData = async () => {
    try {
      const notifParams = user ? { user: user.id, role: user.role } : { role: 'GUEST' };
      const [
        statsRes,
        sportsRes,
        teamsRes,
        playersRes,
        tournamentsRes,
        matchesRes,
        bookingsRes,
        equipmentRes,
        issuesRes,
        certificatesRes,
        notificationsRes,
        orgsRes,
        coachHistRes,
        testReportsRes
      ] = await Promise.allSettled([
        sportsAPI.getStats(),
        sportsAPI.getSports(),
        sportsAPI.getTeams(),
        sportsAPI.getPlayers(),
        sportsAPI.getTournaments(),
        sportsAPI.getMatches(),
        sportsAPI.getBookings(),
        sportsAPI.getEquipment(),
        sportsAPI.getEquipmentIssues(),
        sportsAPI.getCertificates(),
        sportsAPI.getNotifications(notifParams),
        sportsAPI.getOrganizations(),
        sportsAPI.getCoachHistory(),
        sportsAPI.getTestReports(),
      ]);

      if (statsRes.status === 'fulfilled') setStats(statsRes.value.data);
      if (sportsRes.status === 'fulfilled') setSports(sportsRes.value.data);
      if (teamsRes.status === 'fulfilled') setTeams(teamsRes.value.data);
      if (playersRes.status === 'fulfilled') setPlayers(playersRes.value.data);
      if (tournamentsRes.status === 'fulfilled') setTournaments(tournamentsRes.value.data);
      if (matchesRes.status === 'fulfilled') setMatches(matchesRes.value.data);
      if (bookingsRes.status === 'fulfilled') setBookings(bookingsRes.value.data);
      if (equipmentRes.status === 'fulfilled') setEquipment(equipmentRes.value.data);
      if (issuesRes.status === 'fulfilled') setIssues(issuesRes.value.data);
      if (certificatesRes.status === 'fulfilled') setCertificates(certificatesRes.value.data);
      if (notificationsRes.status === 'fulfilled') setNotifications(notificationsRes.value.data);
      if (orgsRes.status === 'fulfilled') setOrganizations(orgsRes.value.data);
      if (coachHistRes.status === 'fulfilled') setCoachHistories(coachHistRes.value.data);
      if (testReportsRes.status === 'fulfilled') setTestReports(testReportsRes.value.data);
    } catch (err) {
      console.error('Error fetching data:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
    const notifParams = user ? { user: user.id, role: user.role } : { role: 'GUEST' };
    // Auto refresh scoreboard and notifications every 10 seconds
    const timer = setInterval(() => {
      sportsAPI.getMatches().then((res) => setMatches(res.data)).catch(() => {});
      sportsAPI.getNotifications(notifParams).then((res) => setNotifications(res.data)).catch(() => {});
    }, 10000);
    return () => clearInterval(timer);
  }, [user?.id, user?.role]);

  const handleLogout = () => {
    localStorage.removeItem('sports_token');
    localStorage.removeItem('sports_refresh');
    localStorage.removeItem('sports_user');
    setUser(null);
    setActiveTab('scores');
  };

  const unreadCount = notifications.filter(n => !n.is_read).length;
  const userRole = user?.role || 'GUEST';

  // Construct Role-Based Access Control (RBAC) Tabs strictly based on user role
  let tabs = [];

  if (!user) {
    // Unauthenticated Guest View
    tabs = [
      { id: 'scores', label: 'Live Scoreboard', icon: <Radio size={16} color="#ef4444" />, badge: matches.filter(m => m.status === 'LIVE').length > 0 ? 'LIVE' : null },
      { id: 'dashboard', label: 'Public Overview', icon: <LayoutDashboard size={16} /> },
      { id: 'tournaments', label: 'Tournaments', icon: <Trophy size={16} /> },
      { id: 'notifications', label: 'Public Notices', icon: <Bell size={16} /> },
    ];
  } else if (userRole === 'ADMIN') {
    // Full Administration Rights
    tabs = [
      { id: 'dashboard', label: 'Admin Dashboard', icon: <LayoutDashboard size={16} /> },
      { id: 'scores', label: 'Live Scoreboard', icon: <Radio size={16} color="#ef4444" />, badge: matches.filter(m => m.status === 'LIVE').length > 0 ? 'LIVE' : null },
      { id: 'organizations', label: 'Organizations', icon: <Building2 size={16} color="#8b5cf6" />, badge: 'ADMIN' },
      { id: 'add-candidate', label: 'Add New Candidate', icon: <UserPlus size={16} color="#2563eb" />, badge: 'EXCLUSIVE' },
      { id: 'tournaments', label: 'Tournaments', icon: <Trophy size={16} /> },
      { id: 'teams', label: 'Teams', icon: <Shield size={16} /> },
      { id: 'players', label: 'Players Directory', icon: <Users size={16} /> },
      { id: 'attendance', label: 'Attendance Sheet', icon: <CalendarCheck size={16} /> },
      { id: 'bookings', label: 'Ground Bookings', icon: <MapPin size={16} /> },
      { id: 'equipment', label: 'Equipment & Stock', icon: <Package size={16} /> },
      { id: 'certificates', label: 'Certificates', icon: <Award size={16} /> },
      { id: 'notifications', label: 'Notices', icon: <Bell size={16} />, badge: unreadCount > 0 ? String(unreadCount) : null },
      { id: 'feedback', label: 'Inquiries & Grievances', icon: <MessageSquare size={16} /> },
    ];
  } else if (userRole === 'ORGANIZER' || userRole === 'ORGANIZATION') {
    // Organization Rights (Exclusive Ground Booking & Coach Selection)
    tabs = [
      { id: 'dashboard', label: 'Org Dashboard', icon: <LayoutDashboard size={16} /> },
      { id: 'scores', label: 'Live Scoreboard', icon: <Radio size={16} color="#ef4444" />, badge: matches.filter(m => m.status === 'LIVE').length > 0 ? 'LIVE' : null },
      { id: 'manage-coaches', label: 'Manage & Appoint Coaches', icon: <UserCheck size={16} color="#10b981" />, badge: 'ORG' },
      { id: 'bookings', label: 'Book Grounds', icon: <MapPin size={16} color="#8b5cf6" />, badge: 'EXCLUSIVE' },
      { id: 'tournaments', label: 'Tournaments', icon: <Trophy size={16} /> },
      { id: 'teams', label: 'Teams', icon: <Shield size={16} /> },
      { id: 'players', label: 'Players', icon: <Users size={16} /> },
      { id: 'equipment', label: 'Equipment Requests', icon: <Package size={16} /> },
      { id: 'certificates', label: 'Certificates', icon: <Award size={16} /> },
      { id: 'notifications', label: 'Notices', icon: <Bell size={16} />, badge: unreadCount > 0 ? String(unreadCount) : null },
      { id: 'feedback', label: 'Inquiries', icon: <MessageSquare size={16} /> },
    ];
  } else if (userRole === 'COACH') {
    // Coach Rights (Round-Figure Attendance, Select/Reject, Test Reports, Score Portal, Booked Grounds View Only)
    tabs = [
      { id: 'dashboard', label: 'Coach Dashboard', icon: <LayoutDashboard size={16} /> },
      { id: 'scores', label: 'Match Scores & Portal', icon: <Radio size={16} color="#ef4444" />, badge: 'UPDATE' },
      { id: 'attendance', label: 'Match Attendance', icon: <CalendarCheck size={16} color="#2563eb" />, badge: 'ROUND FIG' },
      { id: 'test-reports', label: 'Player Test Reports', icon: <Activity size={16} color="#10b981" /> },
      { id: 'players', label: 'Player Selection & Squad', icon: <Users size={16} /> },
      { id: 'teams', label: 'Teams', icon: <Shield size={16} /> },
      { id: 'bookings', label: 'Booked Grounds Schedule', icon: <MapPin size={16} />, badge: 'VIEW' },
      { id: 'equipment', label: 'Equipment Requirements', icon: <Package size={16} /> },
      { id: 'feedback', label: 'Inquiries to Org', icon: <MessageSquare size={16} /> },
      { id: 'notifications', label: 'Notices', icon: <Bell size={16} /> },
    ];
  } else {
    // Player Rights (Profile, Round-Figure Attendance, Test Report, Booked Grounds Schedule, Inquiries to Coach/Org)
    tabs = [
      { id: 'dashboard', label: 'Player Dashboard', icon: <LayoutDashboard size={16} /> },
      { id: 'scores', label: 'Live Scoreboard', icon: <Radio size={16} color="#ef4444" />, badge: matches.filter(m => m.status === 'LIVE').length > 0 ? 'LIVE' : null },
      { id: 'players', label: 'My Athletic Profile', icon: <Users size={16} /> },
      { id: 'attendance', label: 'My Attendance', icon: <CalendarCheck size={16} color="#2563eb" /> },
      { id: 'test-reports', label: 'My Physical Test Report', icon: <Activity size={16} color="#10b981" /> },
      { id: 'bookings', label: 'Grounds Schedule', icon: <MapPin size={16} />, badge: 'VIEW' },
      { id: 'certificates', label: 'My Certificates', icon: <Award size={16} /> },
      { id: 'feedback', label: 'Send Inquiry (Coach / Org)', icon: <MessageSquare size={16} /> },
      { id: 'notifications', label: 'Notices', icon: <Bell size={16} /> },
    ];
  }

  // Ensure active tab exists in current role tabs
  useEffect(() => {
    const tabExists = tabs.some(t => t.id === activeTab);
    if (!tabExists && activeTab !== 'candidate-detail' && tabs.length > 0) {
      setActiveTab(tabs[0].id);
    }
  }, [userRole]);

  return (
    <div className="app-container">
      {/* Top Navbar */}
      <Navbar
        user={user}
        darkMode={darkMode}
        setDarkMode={setDarkMode}
        unreadCount={unreadCount}
        players={players}
        organizations={organizations}
        coachHistories={coachHistories}
        onOpenNotifications={() => setActiveTab('notifications')}
        onOpenLogin={() => setLoginModalOpen(true)}
        onLogout={handleLogout}
        onSelectPlayerProfile={() => setActiveTab('players')}
        onNavigateTab={(tab) => setActiveTab(tab)}
        onSelectCandidate={handleSelectCandidate}
        onToggleMobileApp={() => {
          setMobileAppOpen(true);
          setTimeout(() => {
            const el = document.getElementById('mobile-app-section');
            if (el) el.scrollIntoView({ behavior: 'smooth' });
          }, 100);
        }}
      />

      {/* Guest Mode Banner when Logged Out */}
      {!user && (
        <div className="guest-banner" style={{
          background: 'linear-gradient(90deg, #1e293b, #0f172a)',
          color: '#ffffff',
          padding: '12px 20px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: 12,
          borderBottom: '1px solid var(--border-color)',
        }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <Lock size={18} color="#f59e0b" />
            <div>
              <span style={{ fontWeight: 800, fontSize: 13.5 }}>🔒 Guest Mode / Signed Out:</span>{' '}
              <span style={{ fontSize: 13, color: '#cbd5e1' }}>
                Sign in with your username and password, or register as a new athlete to access the portal.
              </span>
            </div>
          </div>

          <button
            onClick={() => setLoginModalOpen(true)}
            className="btn-primary"
            style={{ padding: '6px 16px', fontSize: 12, gap: 6 }}
          >
            <LogIn size={14} /> Sign In / Register
          </button>
        </div>
      )}

      {/* Navigation Tabs Bar with Smooth Horizontal Scrolling & Scroll Controls */}
      <div className="nav-container">
        <button
          type="button"
          onClick={() => scrollNav('left')}
          className="nav-scroll-btn nav-scroll-left"
          title="Scroll navigation tabs left"
          aria-label="Scroll tabs left"
        >
          <ChevronLeft size={16} />
        </button>

        <nav
          className="nav-bar"
          ref={navScrollRef}
          onWheel={handleNavWheel}
        >
          <div className="nav-tabs">
            {tabs.map((tab) => {
              const isActive = activeTab === tab.id;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`nav-tab ${isActive ? 'active' : ''}`}
                >
                  {tab.icon}
                  <span>{tab.label}</span>
                  {tab.badge && (
                    <span style={{
                      fontSize: 9.5,
                      fontWeight: 900,
                      padding: '1px 6px',
                      borderRadius: 10,
                      backgroundColor: tab.badge === 'LIVE' ? '#dc2626' : tab.badge === 'EXCLUSIVE' ? '#8b5cf6' : '#2563eb',
                      color: '#ffffff'
                    }}>
                      {tab.badge}
                    </span>
                  )}
                </button>
              );
            })}
          </div>
        </nav>

        <button
          type="button"
          onClick={() => scrollNav('right')}
          className="nav-scroll-btn nav-scroll-right"
          title="Scroll navigation tabs right"
          aria-label="Scroll tabs right"
        >
          <ChevronRight size={16} />
        </button>
      </div>

      {/* Main Content Body */}
      <main className="main-content">
        {activeTab === 'dashboard' && (
          <DashboardView
            stats={stats}
            matches={matches}
            tournaments={tournaments}
            user={user}
            setActiveTab={setActiveTab}
          />
        )}

        {activeTab === 'scores' && (
          <ScoreboardView
            matches={matches}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'organizations' && (
          <OrganizationsView
            organizations={organizations}
            sports={sports}
            coaches={coachHistories}
            teams={teams}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'manage-coaches' && (
          <ManageCoachesView
            coaches={coachHistories}
            organizations={organizations}
            teams={teams}
            sports={sports}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'test-reports' && (
          <PlayerTestReportsView
            reports={testReports}
            players={players}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'players' && (
          <PlayersView
            players={players}
            sports={sports}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'tournaments' && (
          <TournamentsView
            tournaments={tournaments}
            sports={sports}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'teams' && (
          <TeamsView
            teams={teams}
            sports={sports}
            coaches={coachHistories}
            organizations={organizations}
            players={players}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'attendance' && (
          <AttendanceView
            players={players}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'bookings' && (
          <GroundBookingsView
            bookings={bookings}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'equipment' && (
          <EquipmentView
            equipment={equipment}
            issues={issues}
            sports={sports}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'add-candidate' && (
          <AddCandidateView
            sports={sports}
            teams={teams}
            players={players}
            user={user}
            onRefresh={loadData}
            setActiveTab={setActiveTab}
          />
        )}

        {activeTab === 'certificates' && (
          <CertificatesView
            certificates={certificates}
            user={user}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'notifications' && (
          <NotificationsView
            notifications={notifications}
            onRefresh={loadData}
          />
        )}

        {activeTab === 'feedback' && (
          <FeedbackView
            user={user}
            onRefresh={loadData}
          />
        )}

        {/* Dedicated Full Page Candidate Detail View (Opened upon clicking search result) */}
        {activeTab === 'candidate-detail' && (
          <CandidateDetailPage
            candidate={selectedCandidate}
            user={user}
            onBack={() => setActiveTab(previousTab || 'dashboard')}
            onNavigateTab={(tab) => setActiveTab(tab)}
          />
        )}

        {/* Dedicated Responsive Mobile App Connection & QR Code Box */}
        <MobileAppSection
          isOpen={mobileAppOpen}
          onToggle={() => setMobileAppOpen(!mobileAppOpen)}
          onClose={() => setMobileAppOpen(false)}
        />
      </main>

      {/* Login & Register Modal */}
      <LoginModal
        isOpen={loginModalOpen}
        onClose={() => setLoginModalOpen(false)}
        onLoginSuccess={(u) => setUser(u)}
      />

      {/* Footer */}
      <footer style={{
        marginTop: 40,
        padding: '24px 20px',
        borderTop: '1px solid var(--border-color)',
        textAlign: 'center',
        fontSize: 12.5,
        color: 'var(--text-muted)'
      }}>
        <div>
          <strong>Sports Complex Management System</strong> — Centralized Athletic Administration & Facility Operations
        </div>
        <div style={{ marginTop: 4 }}>
          © 2026 Sports Complex Directorate. All rights reserved.
        </div>
      </footer>
    </div>
  );
}
