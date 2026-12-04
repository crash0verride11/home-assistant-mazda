"""Constants for the Mazda Connected Services integration."""

DOMAIN = "mazda_cs"

# Persisted config entry key for FCM credentials (android_id, security_token, etc.)
CONF_FCM_CREDENTIALS = "fcm_credentials"

# Option: whether push notification registration (FCM) is enabled
CONF_ENABLE_PUSH = "enable_push_notifications"

# Options flow: dev (δ) sensors and the MyMazda vehicle image entities
CONF_ENABLE_DEV_SENSORS = "enable_dev_sensors"
CONF_ENABLE_VEHICLE_IMAGES = "enable_vehicle_images"


# Dispatcher signal sent when the vehicle image select changes; format with the VIN
SIGNAL_BG_IMAGE_SELECTED = f"{DOMAIN}_bg_image_selected_{{}}"
