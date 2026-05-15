-- CONCLAVE Core Database Schema (PostgreSQL)
-- Optimized for Relationship Intelligence and Event Orchestration

-- 1. Membership & Identity
CREATE TABLE members (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    bio TEXT,
    agency_score FLOAT DEFAULT 0.0, -- Qualitative vetting score
    rt_score FLOAT DEFAULT 1.0,     -- Reputation/Trust score
    status TEXT DEFAULT 'pending',  -- pending, active, suspended, alumni
    joined_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    last_active TIMESTAMP WITH TIME ZONE,
    metadata JSONB                  -- Flexible storage for behavioral signals
);

CREATE TABLE referrals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    referrer_id UUID REFERENCES members(id),
    invitee_email TEXT NOT NULL,
    status TEXT DEFAULT 'invited',
    converted_id UUID REFERENCES members(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Behavioral Profiling (Vector Search Prep)
CREATE TABLE member_profiles (
    member_id UUID PRIMARY KEY REFERENCES members(id),
    values_vector VECTOR(1536),     -- For OpenAI/Cohere embeddings
    interests TEXT[],
    communication_style TEXT,
    goals_summary TEXT,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Event Infrastructure
CREATE TABLE events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL,
    description TEXT,
    city TEXT NOT NULL,
    venue_id UUID,
    start_time TIMESTAMP WITH TIME ZONE NOT NULL,
    end_time TIMESTAMP WITH TIME ZONE NOT NULL,
    capacity INTEGER,
    event_type TEXT,                -- 'Salon', 'Founder Circle', 'Long Table'
    status TEXT DEFAULT 'scheduled' -- scheduled, live, completed, cancelled
);

CREATE TABLE event_participation (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_id UUID REFERENCES events(id),
    member_id UUID REFERENCES members(id),
    seating_group_id INTEGER,
    checked_in_at TIMESTAMP WITH TIME ZONE,
    phone_surrendered BOOLEAN DEFAULT FALSE,
    feedback_rating INTEGER,        -- 1-5
    interaction_notes TEXT,
    UNIQUE(event_id, member_id)
);

-- 4. Relationship Graph Metadata (Mirrored in Neo4j)
CREATE TABLE relationships (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    member_a UUID REFERENCES members(id),
    member_b UUID REFERENCES members(id),
    strength FLOAT DEFAULT 0.0,
    interaction_count INTEGER DEFAULT 0,
    last_interaction TIMESTAMP WITH TIME ZONE,
    tags TEXT[],                    -- 'Collaborators', 'Mentorship', 'Peer'
    UNIQUE(member_a, member_b)
);

-- 5. Governance & Safety
CREATE TABLE incidents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    reported_by UUID REFERENCES members(id),
    against_member UUID REFERENCES members(id),
    event_id UUID REFERENCES events(id),
    category TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'open',     -- open, investigating, resolved, dismissed
    resolution_action TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 6. Analytics & Intelligence
CREATE TABLE community_health_metrics (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    city TEXT,
    active_members_count INTEGER,
    avg_rt_score FLOAT,
    interaction_density FLOAT,      -- Graph connectivity metric
    sentiment_score FLOAT
);
