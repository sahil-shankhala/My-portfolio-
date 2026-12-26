import React, { useState, useEffect } from 'react';
import {
  StyleSheet,
  Text,
  View,
  ScrollView,
  TouchableOpacity,
  SafeAreaView,
  StatusBar,
  Dimensions,
  Alert
} from 'react-native';

const API_HOST = 'http://192.168.1.87:8000/api'; // Connects to Django Backend from real mobile phone or emulator

export default function App() {
  const [activeTab, setActiveTab] = useState('scores');
  const [darkMode, setDarkMode] = useState(true);
  const [role, setRole] = useState('ADMIN');
  const [matches, setMatches] = useState([
    {
      id: 1,
      sport: 'Cricket',
      teamA: 'Titan Strikers',
      teamB: 'Phoenix Warriors',
      scoreA: '178/4 (18.2 ov)',
      scoreB: '165/7 (20.0 ov)',
      status: 'LIVE',
      detail: 'Titan Strikers need 12 runs in 10 balls | Sahil 64*(38)',
      venue: 'Main Cricket Oval - Pitch 1'
    },
    {
      id: 2,
      sport: 'Football',
      teamA: 'Royal Falcons FC',
      teamB: 'Titan Strikers',
      scoreA: '3',
      scoreB: '1',
      status: 'COMPLETED',
      detail: 'Full Time: Royal Falcons FC won 3 - 1',
      venue: 'Synthetic Football Turf A'
    }
  ]);

  const [players, setPlayers] = useState([
    { id: 1, name: 'Sahil Shankhala', sport: 'Cricket', role: 'All-Rounder', jersey: 7, matches: 28, runs: 842, wkts: 34, fitness: 94 },
    { id: 2, name: 'Rohit Verma', sport: 'Cricket', role: 'Fast Bowler', jersey: 18, matches: 24, runs: 210, wkts: 42, fitness: 89 },
    { id: 3, name: 'Priya Patel', sport: 'Badminton', role: 'Singles Champ', jersey: 1, matches: 32, runs: 148, wkts: 28, fitness: 96 }
  ]);

  const theme = darkMode ? darkTheme : lightTheme;

  const handleScoreAdd = (val) => {
    setMatches(prev => prev.map(m => {
      if (m.id === 1) {
        const parts = m.scoreA.split('/');
        const runs = (parseInt(parts[0]) || 0) + val;
        const wkts = parts[1] || '4';
        return { ...m, scoreA: `${runs}/${wkts}` };
      }
      return m;
    }));
  };

  return (
    <SafeAreaView style={[styles.container, { backgroundColor: theme.bg }]}>
      <StatusBar barStyle={darkMode ? 'light-content' : 'dark-content'} />

      {/* Header */}
      <View style={[styles.header, { backgroundColor: theme.card, borderBottomColor: theme.border }]}>
        <View>
          <Text style={[styles.headerTitle, { color: theme.text }]}>SPORTS COMPLEX</Text>
          <Text style={[styles.headerSubtitle, { color: theme.subtext }]}>BCA Minor Project (Rahul & Sahil)</Text>
        </View>

        <View style={styles.headerRight}>
          <TouchableOpacity
            style={[styles.roleBadge, { backgroundColor: theme.badgeBg }]}
            onPress={() => setRole(r => r === 'ADMIN' ? 'COACH' : r === 'COACH' ? 'PLAYER' : 'ADMIN')}
          >
            <Text style={[styles.roleText, { color: theme.badgeText }]}>{role}</Text>
          </TouchableOpacity>

          <TouchableOpacity
            style={[styles.themeBtn, { backgroundColor: theme.cardSubtle }]}
            onPress={() => setDarkMode(!darkMode)}
          >
            <Text style={{ fontSize: 16 }}>{darkMode ? '☀️' : '🌙'}</Text>
          </TouchableOpacity>
        </View>
      </View>

      {/* Top Tabs */}
      <View style={[styles.tabBar, { backgroundColor: theme.card, borderBottomColor: theme.border }]}>
        <TouchableOpacity
          style={[styles.tabItem, activeTab === 'scores' && { borderBottomColor: '#2563eb', borderBottomWidth: 3 }]}
          onPress={() => setActiveTab('scores')}
        >
          <Text style={[styles.tabText, { color: activeTab === 'scores' ? '#2563eb' : theme.subtext }]}>🔴 Live Scoreboard</Text>
        </TouchableOpacity>

        <TouchableOpacity
          style={[styles.tabItem, activeTab === 'players' && { borderBottomColor: '#2563eb', borderBottomWidth: 3 }]}
          onPress={() => setActiveTab('players')}
        >
          <Text style={[styles.tabText, { color: activeTab === 'players' ? '#2563eb' : theme.subtext }]}>🏃 Players</Text>
        </TouchableOpacity>

        <TouchableOpacity
          style={[styles.tabItem, activeTab === 'facilities' && { borderBottomColor: '#2563eb', borderBottomWidth: 3 }]}
          onPress={() => setActiveTab('facilities')}
        >
          <Text style={[styles.tabText, { color: activeTab === 'facilities' ? '#2563eb' : theme.subtext }]}>🏟️ Grounds</Text>
        </TouchableOpacity>
      </View>

      <ScrollView contentContainerStyle={styles.content}>
        {/* SCOREBOARD VIEW */}
        {activeTab === 'scores' && (
          <View>
            <Text style={[styles.sectionTitle, { color: theme.text }]}>Live & Scheduled Matches</Text>

            {matches.map(m => (
              <View key={m.id} style={[styles.card, { backgroundColor: theme.card, borderColor: theme.border }]}>
                <View style={styles.cardHeader}>
                  <Text style={[styles.sportTag, { color: theme.subtext }]}>{m.sport.toUpperCase()}</Text>
                  <View style={[styles.statusBadge, { backgroundColor: m.status === 'LIVE' ? '#fee2e2' : '#d1fae5' }]}>
                    <Text style={{ color: m.status === 'LIVE' ? '#dc2626' : '#059669', fontSize: 11, fontWeight: 'bold' }}>
                      {m.status}
                    </Text>
                  </View>
                </View>

                <View style={styles.scoreRow}>
                  <View style={styles.teamBox}>
                    <Text style={[styles.teamName, { color: theme.text }]}>{m.teamA}</Text>
                    <Text style={[styles.scoreNumber, { color: '#2563eb' }]}>{m.scoreA}</Text>
                  </View>

                  <Text style={[styles.vsText, { color: theme.subtext }]}>VS</Text>

                  <View style={styles.teamBox}>
                    <Text style={[styles.teamName, { color: theme.text }]}>{m.teamB}</Text>
                    <Text style={[styles.scoreNumber, { color: theme.text }]}>{m.scoreB}</Text>
                  </View>
                </View>

                <View style={[styles.detailBox, { backgroundColor: theme.cardSubtle }]}>
                  <Text style={[styles.detailText, { color: theme.accent }]}>⚡ {m.detail}</Text>
                </View>

                <Text style={[styles.venueText, { color: theme.subtext }]}>📍 {m.venue}</Text>

                {/* Score Controls for Coach/Admin */}
                {['ADMIN', 'COACH'].includes(role) && m.status === 'LIVE' && (
                  <View style={styles.controlRow}>
                    <TouchableOpacity style={styles.actionBtn} onPress={() => handleScoreAdd(1)}>
                      <Text style={styles.actionBtnText}>+1</Text>
                    </TouchableOpacity>
                    <TouchableOpacity style={styles.actionBtn} onPress={() => handleScoreAdd(2)}>
                      <Text style={styles.actionBtnText}>+2</Text>
                    </TouchableOpacity>
                    <TouchableOpacity style={[styles.actionBtn, { backgroundColor: '#2563eb' }]} onPress={() => handleScoreAdd(4)}>
                      <Text style={[styles.actionBtnText, { color: '#fff' }]}>+4 FOUR</Text>
                    </TouchableOpacity>
                    <TouchableOpacity style={[styles.actionBtn, { backgroundColor: '#7c3aed' }]} onPress={() => handleScoreAdd(6)}>
                      <Text style={[styles.actionBtnText, { color: '#fff' }]}>+6 SIX</Text>
                    </TouchableOpacity>
                  </View>
                )}
              </View>
            ))}
          </View>
        )}

        {/* PLAYERS VIEW */}
        {activeTab === 'players' && (
          <View>
            <Text style={[styles.sectionTitle, { color: theme.text }]}>Athlete Directory & Data</Text>

            {players.map(p => (
              <View key={p.id} style={[styles.card, { backgroundColor: theme.card, borderColor: theme.border }]}>
                <View style={styles.cardHeader}>
                  <View>
                    <Text style={[styles.playerName, { color: theme.text }]}>{p.name}</Text>
                    <Text style={[styles.playerRole, { color: '#2563eb' }]}>{p.role} • {p.sport}</Text>
                  </View>
                  <View style={styles.jerseyBox}>
                    <Text style={styles.jerseyText}>#{p.jersey}</Text>
                  </View>
                </View>

                <View style={[styles.statsGrid, { backgroundColor: theme.cardSubtle }]}>
                  <View style={styles.statCol}>
                    <Text style={styles.statLabel}>MATCHES</Text>
                    <Text style={[styles.statVal, { color: theme.text }]}>{p.matches}</Text>
                  </View>
                  <View style={styles.statCol}>
                    <Text style={styles.statLabel}>RUNS / PTS</Text>
                    <Text style={[styles.statVal, { color: '#2563eb' }]}>{p.runs}</Text>
                  </View>
                  <View style={styles.statCol}>
                    <Text style={styles.statLabel}>WKTS / AST</Text>
                    <Text style={[styles.statVal, { color: theme.text }]}>{p.wkts}</Text>
                  </View>
                  <View style={styles.statCol}>
                    <Text style={styles.statLabel}>FITNESS</Text>
                    <Text style={[styles.statVal, { color: '#059669' }]}>{p.fitness}%</Text>
                  </View>
                </View>
              </View>
            ))}
          </View>
        )}

        {/* GROUNDS VIEW */}
        {activeTab === 'facilities' && (
          <View>
            <Text style={[styles.sectionTitle, { color: theme.text }]}>Sports Complex Facilities</Text>
            {[
              { name: 'Main Cricket Oval & Pitch 1', type: 'Outdoor', status: 'Booked by Coach Rahul (06:30 - 09:30 AM)' },
              { name: 'Synthetic Football Astro Turf A', type: 'Outdoor', status: 'Available for Booking' },
              { name: 'Indoor Badminton Wooden Court 1', type: 'Indoor', status: 'Pending Approval (17:00 - 19:00)' },
              { name: 'Basketball FIBA Arena', type: 'Indoor/Outdoor', status: 'Open Session' }
            ].map((f, i) => (
              <View key={i} style={[styles.card, { backgroundColor: theme.card, borderColor: theme.border }]}>
                <Text style={[styles.teamName, { color: theme.text }]}>{f.name}</Text>
                <Text style={{ fontSize: 12, color: '#2563eb', marginTop: 2 }}>{f.type} Facility</Text>
                <Text style={{ fontSize: 13, color: theme.subtext, marginTop: 8 }}>Status: {f.status}</Text>
              </View>
            ))}
          </View>
        )}
      </ScrollView>
    </SafeAreaView>
  );
}

const lightTheme = {
  bg: '#f8fafc',
  card: '#ffffff',
  cardSubtle: '#f1f5f9',
  border: '#e2e8f0',
  text: '#0f172a',
  subtext: '#64748b',
  badgeBg: '#dbeafe',
  badgeText: '#1e40af',
  accent: '#2563eb'
};

const darkTheme = {
  bg: '#090d16',
  card: '#0f172a',
  cardSubtle: '#1e293b',
  border: '#1e293b',
  text: '#f8fafc',
  subtext: '#94a3b8',
  badgeBg: 'rgba(59, 130, 246, 0.2)',
  badgeText: '#60a5fa',
  accent: '#3b82f6'
};

const styles = StyleSheet.create({
  container: { flex: 1 },
  header: {
    paddingHorizontal: 16,
    paddingVertical: 12,
    borderBottomWidth: 1,
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  headerTitle: { fontSize: 16, fontWeight: '900', letterSpacing: 0.5 },
  headerSubtitle: { fontSize: 11, marginTop: 1 },
  headerRight: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  roleBadge: { paddingHorizontal: 10, paddingVertical: 4, borderRadius: 8 },
  roleText: { fontSize: 11, fontWeight: '800' },
  themeBtn: { width: 34, height: 34, borderRadius: 8, alignItems: 'center', justifyContent: 'center' },
  tabBar: { flexDirection: 'row', borderBottomWidth: 1 },
  tabItem: { flex: 1, paddingVertical: 12, alignItems: 'center' },
  tabText: { fontSize: 13, fontWeight: '700' },
  content: { padding: 16, gap: 16 },
  sectionTitle: { fontSize: 18, fontWeight: '800', marginBottom: 12 },
  card: { padding: 16, borderRadius: 16, borderWidth: 1, marginBottom: 14 },
  cardHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 },
  sportTag: { fontSize: 11, fontWeight: '700' },
  statusBadge: { paddingHorizontal: 8, paddingVertical: 3, borderRadius: 6 },
  scoreRow: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginVertical: 10 },
  teamBox: { flex: 1, alignItems: 'center' },
  teamName: { fontSize: 14, fontWeight: '800', textAlign: 'center' },
  scoreNumber: { fontSize: 22, fontWeight: '900', marginTop: 4 },
  vsText: { fontSize: 14, fontWeight: '900', marginHorizontal: 10 },
  detailBox: { padding: 10, borderRadius: 8, marginVertical: 10, alignItems: 'center' },
  detailText: { fontSize: 12.5, fontWeight: '700' },
  venueText: { fontSize: 11.5 },
  controlRow: { flexDirection: 'row', gap: 8, marginTop: 12, paddingTop: 10, borderTopWidth: 1, borderTopColor: '#334155' },
  actionBtn: { flex: 1, paddingVertical: 8, backgroundColor: '#334155', borderRadius: 8, alignItems: 'center' },
  actionBtnText: { fontSize: 12, fontWeight: '800', color: '#fff' },
  playerName: { fontSize: 16, fontWeight: '800' },
  playerRole: { fontSize: 12, fontWeight: '600', marginTop: 2 },
  jerseyBox: { width: 36, height: 36, borderRadius: 8, backgroundColor: 'rgba(37,99,235,0.15)', alignItems: 'center', justifyContent: 'center' },
  jerseyText: { color: '#2563eb', fontWeight: '900', fontSize: 14 },
  statsGrid: { flexDirection: 'row', borderRadius: 10, padding: 10, marginTop: 12 },
  statCol: { flex: 1, alignItems: 'center' },
  statLabel: { fontSize: 9, fontWeight: '700', color: '#64748b' },
  statVal: { fontSize: 15, fontWeight: '900', marginTop: 2 }
});

