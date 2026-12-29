-- Job-Track tables. Safe to run more than once.
CREATE TABLE IF NOT EXISTS public.applications (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    company    text NOT NULL,
    role       text NOT NULL,
    status     text NOT NULL DEFAULT 'saved'
               CHECK (status IN ('saved', 'applied', 'interviewing', 'offer', 'rejected', 'withdrawn')),
    applied_on date,            -- empty until you apply
    url        text,
    notes      text,
    created_at timestamptz NOT NULL DEFAULT now()
);
