BEGIN;

CREATE TABLE IF NOT EXISTS public.users (
    id          BIGSERIAL    NOT NULL,
    email       TEXT         NOT NULL,
    password    TEXT         NOT NULL,
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT now(),
    CONSTRAINT users_pkey PRIMARY KEY (id),
    CONSTRAINT users_email_key UNIQUE (email)
);

CREATE TABLE IF NOT EXISTS public.posts (
    id          BIGSERIAL    NOT NULL,
    title       VARCHAR(50)  NOT NULL,
    content     TEXT         NOT NULL,
    published   BOOLEAN      NOT NULL DEFAULT true,
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT now(),
    user_id     BIGINT       NOT NULL,
    CONSTRAINT posts_pkey PRIMARY KEY (id),
    CONSTRAINT posts_users_fkey FOREIGN KEY (user_id)
        REFERENCES public.users (id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS public.votes (
    user_id  BIGINT  NOT NULL,
    post_id  BIGINT  NOT NULL,
    CONSTRAINT votes_pkey PRIMARY KEY (user_id, post_id),
    CONSTRAINT votes_user_id_fkey FOREIGN KEY (user_id)
        REFERENCES public.users (id) ON DELETE CASCADE,
    CONSTRAINT votes_post_id_fkey FOREIGN KEY (post_id)
        REFERENCES public.posts (id) ON DELETE CASCADE
);

COMMIT;