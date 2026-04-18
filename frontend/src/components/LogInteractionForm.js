import React, { useState, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { createInteraction } from '../redux/interactionSlice';
import { fetchHCPs } from '../redux/hcpSlice';
import './LogInteractionForm.css';

const LogInteractionForm = () => {
  const dispatch = useDispatch();
  const hcps = useSelector(state => state.hcps.items);

  const [formData, setFormData] = useState({
    hcp_id: '',
    interaction_type: 'meeting',
    date: '',
    time: '',
    attendees: '',
    topics_discussed: '',
    materials_shared: '',
    samples_distributed: '',
    sentiment: 'neutral',
    outcomes: '',
    follow_up_actions: '',
  });

  useEffect(() => {
    dispatch(fetchHCPs());
  }, [dispatch]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    const dataToSubmit = {
      ...formData,
      hcp_id: parseInt(formData.hcp_id),
      date: new Date(formData.date).toISOString(),
    };

    try {
      await dispatch(createInteraction(dataToSubmit)).unwrap();
      alert('✅ Interaction logged successfully!');
      // Reset form
      setFormData({
        hcp_id: '',
        interaction_type: 'meeting',
        date: '',
        time: '',
        attendees: '',
        topics_discussed: '',
        materials_shared: '',
        samples_distributed: '',
        sentiment: 'neutral',
        outcomes: '',
        follow_up_actions: '',
      });
    } catch (error) {
      alert('❌ Error logging interaction: ' + error.message);
    }
  };

  return (
    <div className="log-interaction-form">
      <h2>Log HCP Interaction</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-section">
          <h3>Interaction Details</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="hcp_id">HCP Name *</label>
              <select
                id="hcp_id"
                name="hcp_id"
                value={formData.hcp_id}
                onChange={handleChange}
                required
              >
                <option value="">Search or select HCP...</option>
                {hcps.map(hcp => (
                  <option key={hcp.id} value={hcp.id}>
                    {hcp.name} - {hcp.specialty || 'N/A'}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="interaction_type">Interaction Type *</label>
              <select
                id="interaction_type"
                name="interaction_type"
                value={formData.interaction_type}
                onChange={handleChange}
                required
              >
                <option value="meeting">Meeting</option>
                <option value="call">Call</option>
                <option value="email">Email</option>
                <option value="conference">Conference</option>
                <option value="sample_drop">Sample Drop</option>
              </select>
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="date">Date *</label>
              <input
                type="date"
                id="date"
                name="date"
                value={formData.date}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="time">Time</label>
              <input
                type="time"
                id="time"
                name="time"
                value={formData.time}
                onChange={handleChange}
              />
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="attendees">Attendees</label>
            <input
              type="text"
              id="attendees"
              name="attendees"
              value={formData.attendees}
              onChange={handleChange}
              placeholder="Enter names or search..."
            />
          </div>

          <div className="form-group">
            <label htmlFor="topics_discussed">Topics Discussed *</label>
            <textarea
              id="topics_discussed"
              name="topics_discussed"
              value={formData.topics_discussed}
              onChange={handleChange}
              placeholder="Enter key discussion points..."
              rows="4"
              required
            />
            <button type="button" className="voice-note-btn">
              🎤 Summarize from Voice Note (Requires Consent)
            </button>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="materials_shared">Materials Shared / Samples Distributed</label>
              <input
                type="text"
                id="materials_shared"
                name="materials_shared"
                value={formData.materials_shared}
                onChange={handleChange}
                placeholder="No materials added"
              />
              <button type="button" className="search-add-btn">🔍 Search/Add</button>
            </div>

            <div className="form-group">
              <label htmlFor="samples_distributed">Samples Distributed</label>
              <input
                type="text"
                id="samples_distributed"
                name="samples_distributed"
                value={formData.samples_distributed}
                onChange={handleChange}
                placeholder="No samples added"
              />
              <button type="button" className="add-sample-btn">➕ Add Sample</button>
            </div>
          </div>

          <div className="form-group">
            <label>Observed/Inferred HCP Sentiment</label>
            <div className="sentiment-options">
              <label className="radio-option">
                <input
                  type="radio"
                  name="sentiment"
                  value="positive"
                  checked={formData.sentiment === 'positive'}
                  onChange={handleChange}
                />
                <span>😊 Positive</span>
              </label>
              <label className="radio-option">
                <input
                  type="radio"
                  name="sentiment"
                  value="neutral"
                  checked={formData.sentiment === 'neutral'}
                  onChange={handleChange}
                />
                <span>😐 Neutral</span>
              </label>
              <label className="radio-option">
                <input
                  type="radio"
                  name="sentiment"
                  value="negative"
                  checked={formData.sentiment === 'negative'}
                  onChange={handleChange}
                />
                <span>😞 Negative</span>
              </label>
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="outcomes">Outcomes</label>
            <textarea
              id="outcomes"
              name="outcomes"
              value={formData.outcomes}
              onChange={handleChange}
              placeholder="Key outcomes or agreements..."
              rows="3"
            />
          </div>

          <div className="form-group">
            <label htmlFor="follow_up_actions">Follow-up Actions</label>
            <textarea
              id="follow_up_actions"
              name="follow_up_actions"
              value={formData.follow_up_actions}
              onChange={handleChange}
              placeholder="Enter next steps or tasks..."
              rows="3"
            />
          </div>

          <div className="ai-suggestions">
            <p className="suggestion-label">AI-Suggested Follow-ups:</p>
            <ul>
              <li>📅 Schedule follow-up meeting in 2 weeks</li>
              <li>📧 Send Dermatology Poster in PDF</li>
              <li>👔 Add Dr. Sharma to Advisory Board invite list</li>
            </ul>
          </div>
        </div>

        <div className="form-actions">
          <button type="submit" className="btn-primary">
            💾 Log Interaction
          </button>
          <button type="button" className="btn-secondary">
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
};

export default LogInteractionForm;
