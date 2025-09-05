#!/bin/bash
# {{ project_name }} Docker Entrypoint Script
# Created by {{ generator }} at {{ timestamp }}

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Starting {{ project_name }} Container${NC}"

# Function to log messages
log() {
    echo -e "${GREEN}[$(date +'%Y-%m-%d %H:%M:%S')] $1${NC}"
}

warn() {
    echo -e "${YELLOW}[$(date +'%Y-%m-%d %H:%M:%S')] WARNING: $1${NC}"
}

error() {
    echo -e "${RED}[$(date +'%Y-%m-%d %H:%M:%S')] ERROR: $1${NC}"
}

# Wait for dependencies
wait_for_service() {
    local host=$1
    local port=$2
    local service_name=$3
    
    log "Waiting for $service_name to be ready..."
    
    while ! nc -z "$host" "$port"; do
        log "Waiting for $service_name at $host:$port..."
        sleep 2
    done
    
    log "$service_name is ready!"
}

# Database migration function
run_migrations() {
    log "Running database migrations..."
    
    {% if language == 'python' %}
    if [ -f "manage.py" ]; then
        python manage.py migrate
    elif [ -f "alembic.ini" ]; then
        alembic upgrade head
    else
        log "No migration tool found, skipping migrations"
    fi
    {% elif language == 'nodejs' %}
    if [ -f "package.json" ] && npm run | grep -q "migrate"; then
        npm run migrate
    else
        log "No migration script found, skipping migrations"
    fi
    {% elif language == 'php' %}
    if [ -f "artisan" ]; then
        php artisan migrate --force
    else
        log "No Laravel artisan found, skipping migrations"
    fi
    {% endif %}
}

# Setup function
setup() {
    log "Setting up {{ project_name }}..."
    
    # Create necessary directories
    mkdir -p /app/logs
    mkdir -p /app/data
    mkdir -p /app/tmp
    
    # Set permissions
    chmod 755 /app/logs
    chmod 755 /app/data
    chmod 755 /app/tmp
    
    {% if include_database | default(false) %}
    # Wait for database
    if [ -n "$DATABASE_HOST" ] && [ -n "$DATABASE_PORT" ]; then
        wait_for_service "$DATABASE_HOST" "$DATABASE_PORT" "Database"
        run_migrations
    fi
    {% endif %}
    
    {% if include_redis | default(false) %}
    # Wait for Redis
    if [ -n "$REDIS_HOST" ] && [ -n "$REDIS_PORT" ]; then
        wait_for_service "$REDIS_HOST" "$REDIS_PORT" "Redis"
    fi
    {% endif %}
    
    log "Setup completed!"
}

# Health check function
health_check() {
    local port=${PORT:-{{ port | default('8000') }}}
    
    if curl -f "http://localhost:$port/health" >/dev/null 2>&1; then
        return 0
    else
        return 1
    fi
}

# Cleanup function
cleanup() {
    log "Shutting down {{ project_name }}..."
    
    # Kill background processes
    if [ -n "$APP_PID" ]; then
        kill "$APP_PID" 2>/dev/null || true
    fi
    
    log "Cleanup completed"
    exit 0
}

# Signal handlers
trap cleanup SIGTERM SIGINT

# Main execution
main() {
    case "$1" in
        "setup")
            setup
            ;;
        "health")
            if health_check; then
                echo "healthy"
                exit 0
            else
                echo "unhealthy"
                exit 1
            fi
            ;;
        "migrations")
            run_migrations
            ;;
        *)
            # Default startup sequence
            setup
            
            log "Starting {{ project_name }}..."
            
            # Execute the main command
            if [ $# -eq 0 ]; then
                # Default command
                {% if language == 'python' %}
                exec python main.py
                {% elif language == 'nodejs' %}
                exec npm start
                {% elif language == 'php' %}
                exec php -S 0.0.0.0:{{ port | default('8000') }}
                {% else %}
                exec "$@"
                {% endif %}
            else
                exec "$@"
            fi
            ;;
    esac
}

# Run main function
main "$@"