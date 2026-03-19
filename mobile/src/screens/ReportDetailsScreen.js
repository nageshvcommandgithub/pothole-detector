import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ActivityIndicator,
  ScrollView,
  Image,
} from 'react-native';
import axios from 'axios';
import { API_ENDPOINTS, API_CONFIG } from '../../config';

export default function ReportDetailsScreen({ route }) {
  const { reportId } = route.params;
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchReport();
  }, []);

  const fetchReport = async () => {
    try {
      const response = await axios.get(`${API_ENDPOINTS.POTHOLES}/${reportId}`);
      setReport(response.data);
    } catch (error) {
      console.error('Error fetching report:', error);
      alert('Failed to load report details');
    } finally {
      setLoading(false);
    }
  };

  const getSeverityColor = (severity) => {
    const colors = {
      critical: '#D32F2F',
      high: '#F57C00',
      medium: '#FFA000',
      low: '#388E3C',
    };
    return colors[severity] || '#757575';
  };

  const getStatusColor = (status) => {
    const colors = {
      pending: '#FFA000',
      reviewed: '#2196F3',
      in_progress: '#9C27B0',
      fixed: '#4CAF50',
      rejected: '#757575',
    };
    return colors[status] || '#757575';
  };

  if (loading) {
    return (
      <View style={styles.centerContainer}>
        <ActivityIndicator size="large" color="#2196F3" />
      </View>
    );
  }

  if (!report) {
    return (
      <View style={styles.centerContainer}>
        <Text style={styles.errorText}>Report not found</Text>
      </View>
    );
  }

  return (
    <ScrollView style={styles.container}>
      {report.image_path && (
        <Image
          source={{ uri: `${API_CONFIG.BASE_URL}/${report.image_path}` }}
          style={styles.image}
        />
      )}

      <View style={styles.content}>
        <View style={styles.header}>
          <Text style={styles.reportId}>Report #{report.id}</Text>
          <View style={styles.badges}>
            <View style={[styles.badge, { backgroundColor: getSeverityColor(report.severity) }]}>
              <Text style={styles.badgeText}>{report.severity.toUpperCase()}</Text>
            </View>
            <View style={[styles.badge, { backgroundColor: getStatusColor(report.status) }]}>
              <Text style={styles.badgeText}>{report.status.replace('_', ' ').toUpperCase()}</Text>
            </View>
          </View>
        </View>

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>📍 Location</Text>
          <Text style={styles.sectionText}>
            Latitude: {report.latitude.toFixed(6)}
          </Text>
          <Text style={styles.sectionText}>
            Longitude: {report.longitude.toFixed(6)}
          </Text>
          {report.address && (
            <Text style={styles.sectionText}>Address: {report.address}</Text>
          )}
        </View>

        {report.description && (
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>📝 Description</Text>
            <Text style={styles.sectionText}>{report.description}</Text>
          </View>
        )}

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>🔍 Detection Details</Text>
          {report.confidence_score && (
            <Text style={styles.sectionText}>
              Confidence: {(report.confidence_score * 100).toFixed(1)}%
            </Text>
          )}
          {report.pothole_area && (
            <Text style={styles.sectionText}>
              Estimated Area: {report.pothole_area} m²
            </Text>
          )}
          <Text style={styles.sectionText}>
            Severity: {report.severity}
          </Text>
        </View>

        {(report.reporter_name || report.reporter_contact) && (
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>👤 Reporter</Text>
            {report.reporter_name && (
              <Text style={styles.sectionText}>Name: {report.reporter_name}</Text>
            )}
            {report.reporter_contact && (
              <Text style={styles.sectionText}>Contact: {report.reporter_contact}</Text>
            )}
          </View>
        )}

        {report.admin_notes && (
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>📋 Admin Notes</Text>
            <Text style={styles.sectionText}>{report.admin_notes}</Text>
          </View>
        )}

        {report.assigned_to && (
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>👷 Assigned To</Text>
            <Text style={styles.sectionText}>{report.assigned_to}</Text>
          </View>
        )}

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>📅 Timestamps</Text>
          <Text style={styles.sectionText}>
            Created: {new Date(report.created_at).toLocaleString()}
          </Text>
          {report.reviewed_at && (
            <Text style={styles.sectionText}>
              Reviewed: {new Date(report.reviewed_at).toLocaleString()}
            </Text>
          )}
          {report.fixed_at && (
            <Text style={styles.sectionText}>
              Fixed: {new Date(report.fixed_at).toLocaleString()}
            </Text>
          )}
        </View>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  centerContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#f5f5f5',
  },
  image: {
    width: '100%',
    height: 300,
    backgroundColor: '#ddd',
  },
  content: {
    padding: 15,
  },
  header: {
    marginBottom: 20,
  },
  reportId: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#333',
    marginBottom: 10,
  },
  badges: {
    flexDirection: 'row',
    gap: 10,
  },
  badge: {
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 4,
  },
  badgeText: {
    color: '#fff',
    fontSize: 12,
    fontWeight: 'bold',
  },
  section: {
    backgroundColor: '#fff',
    padding: 15,
    borderRadius: 8,
    marginBottom: 10,
    elevation: 1,
  },
  sectionTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#333',
    marginBottom: 8,
  },
  sectionText: {
    fontSize: 14,
    color: '#666',
    marginBottom: 4,
  },
  errorText: {
    fontSize: 16,
    color: '#D32F2F',
  },
});
