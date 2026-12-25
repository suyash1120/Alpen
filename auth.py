SESSION_ACCESS_KEY = "supabase_access_token"
SESSION_PEFRESH_KEY = "supabase_refresh_token"

def save_session(storage, session):
    """Save authentication tokens in server-side user storage."""
    storage[SESSION_ACCESS_KEY] = session.access_token
    storage[SESSION_PEFRESH_KEY] = session.refresh_token

def clear_session(storage):
    """Remove stored authentication tokens."""
    for key in(SESSION_PEFRESH_KEY, SESSION_ACCESS_KEY):
        if key in storage:
            del storage[key]

def sign_up(supabase, email, password, storage):
    """Register a new user."""

    response = supabase.auth.sign_up({
        "email": email,
        "password": password,     
    })
    if response.session:
        save_session(storage, response.session)

    return response

def sign_in(supabase, email, password, storage):
    """Authenticate an existing user."""
    response = supabase.auth.sign_in_with_password({
         "email": email,
         "password": password,

    })

    if not response.session:
        raise RuntimeError("Login did not return an active session.")

    save_session(storage, response.session)

    return response.user

def restore_session(supabase, storage):
    """Restore and validate an existing visitor session."""

    access_token = storage.get(SESSION_ACCESS_KEY)
    refresh_token = storage.get(SESSION_PEFRESH_KEY)

    if not access_token or not refresh_token:
        return None

    try:
        supabase.auth.set_session(
            access_token,
            refresh_token
        )

        response = supabase.auth.get_user()

        current_session = supabase.auth.get_session()

        if current_session:
            save_session(storage, current_session)
        return response.user

    except Exception:
        clear_session(storage)
        return None

def sign_out(supababse, storage):

    """Sign out and clear the visitor's stored session."""

    
    try:
        supababse.auth.sign_out()
    finally:
        clear_session(storage)
