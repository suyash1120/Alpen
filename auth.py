
SESSION_ACCESS_KEY = "supabase_access_token"
SESSION_REFRESH_KEY = "supabase_refresh_token"


def save_session(storage, session):
    """Save authentication tokens in server-side user storage."""
    storage[SESSION_ACCESS_KEY] = session.access_token
    storage[SESSION_REFRESH_KEY] = session.refresh_token


def clear_session(storage):
    """Remove stored authentication tokens."""
    storage.pop(SESSION_ACCESS_KEY, None)
    storage.pop(SESSION_REFRESH_KEY, None)


def sign_up(supabase_client, email, password, storage):
    """Register a new user."""

    response = supabase_client.auth.sign_up({
        "email": email,
        "password": password,
    })

    if response.session:
        save_session(storage, response.session)

    return response


def sign_in(supabase_client, email, password, storage):
    """Authenticate an existing user."""

    response = supabase_client.auth.sign_in_with_password({
        "email": email,
        "password": password,
    })

    if not response.session:
        raise RuntimeError(
            "Login did not return an active session."
        )

    save_session(storage, response.session)

    return response.user


def restore_session(supabase_client, storage):
    """Restore and validate an existing visitor session."""

    access_token = storage.get(SESSION_ACCESS_KEY)
    refresh_token = storage.get(SESSION_REFRESH_KEY)

    if not access_token or not refresh_token:
        return None

    try:
        # Restore the stored session.
        supabase_client.auth.set_session(
            access_token,
            refresh_token
        )

        # Validate the user with Supabase Auth.
        response = supabase_client.auth.get_user()

        # Retrieve the current session, including refreshed tokens.
        current_session = supabase_client.auth.get_session()

        if current_session:
            save_session(storage, current_session)

        return response.user

    except Exception as error:
        print(f"Session restoration failed: {error}")
        clear_session(storage)
        return None


def sign_out(supabase_client, storage):
    """Sign out only the current session."""

    try:
        supabase_client.auth.sign_out(
            options={"scope": "local"}
        )
    finally:
        clear_session(storage)
