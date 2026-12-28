# """
# Django settings for myproject project.
# """

# from pathlib import Path
# import os
# import dj_database_url

# from decouple import config
# from dotenv import load_dotenv
# CSRF_HEADER_NAME = 'HTTP_X_CSRFTOKEN'

# # ==========================================
# # BASE DIRECTORY
# # ==========================================

# BASE_DIR = Path(__file__).resolve().parent.parent

# load_dotenv(BASE_DIR / '.env')

# NAME = config('name', default='Guest')


# # ==========================================
# # SECURITY SETTINGS
# # ==========================================

# DEBUG = 'RENDER' not in os.environ

# if DEBUG:
#     SECRET_KEY = os.environ.get(
#         'SECRET_KEY',
#         'django-local-development-key'
#     )
# else:
#     SECRET_KEY = os.environ['SECRET_KEY']


# ALLOWED_HOSTS = [
#     'viji-django-latest.onrender.com',
#     'localhost',
#     '127.0.0.1',
# ]


# # ==========================================
# # INSTALLED APPLICATIONS
# # ==========================================

# INSTALLED_APPS = [

#     'django.contrib.admin',
#     'django.contrib.auth',
#     'django.contrib.contenttypes',
#     'django.contrib.sessions',
#     'django.contrib.messages',
#     'django.contrib.staticfiles',

#     'django_bootstrap5',

#     'Inventory',
#     'ordermanagement',
#     'authenticate',

#     'rest_framework',
#     'rest_framework_simplejwt',

#     'corsheaders',

# ]


# # ==========================================
# # MIDDLEWARE
# # ==========================================

# MIDDLEWARE = [

#     'django.middleware.security.SecurityMiddleware',

#     'corsheaders.middleware.CorsMiddleware',

#     'whitenoise.middleware.WhiteNoiseMiddleware',

#     'django.contrib.sessions.middleware.SessionMiddleware',

#     'django.middleware.common.CommonMiddleware',

#     'django.middleware.csrf.CsrfViewMiddleware',

#     'django.contrib.auth.middleware.AuthenticationMiddleware',

#     'django.contrib.messages.middleware.MessageMiddleware',

#     'django.middleware.clickjacking.XFrameOptionsMiddleware',

# ]


# # ==========================================
# # URL CONFIGURATION
# # ==========================================

# ROOT_URLCONF = 'myproject.urls'


# # ==========================================
# # TEMPLATES
# # ==========================================

# TEMPLATES = [

#     {
#         'BACKEND': 'django.template.backends.django.DjangoTemplates',

#         'DIRS': [],

#         'APP_DIRS': True,

#         'OPTIONS': {

#             'context_processors': [

#                 'django.template.context_processors.debug',

#                 'django.template.context_processors.request',

#                 'django.contrib.auth.context_processors.auth',

#                 'django.contrib.messages.context_processors.messages',

#             ],

#         },

#     },

# ]


# # ==========================================
# # WSGI
# # ==========================================

# WSGI_APPLICATION = 'myproject.wsgi.application'


# # ==========================================
# # DATABASE CONFIGURATION
# # ==========================================

# if os.environ.get('DATABASE_URL'):

#     DATABASES = {

#         'default': dj_database_url.config(
#             conn_max_age=600,
#             ssl_require=True
#         )

#     }

# else:

#     DATABASES = {

#         'default': {

#             'ENGINE': 'django.db.backends.mysql',

#             'NAME': 'django',

#             'USER': 'root',

#             'PASSWORD': 'root',

#             'HOST': 'localhost',

#             'PORT': '3307',

#         }

#     }


# # ==========================================
# # PASSWORD VALIDATION
# # ==========================================

# AUTH_PASSWORD_VALIDATORS = [

#     {
#         'NAME':
#         'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
#     },

#     {
#         'NAME':
#         'django.contrib.auth.password_validation.MinimumLengthValidator',
#     },

#     {
#         'NAME':
#         'django.contrib.auth.password_validation.CommonPasswordValidator',
#     },

#     {
#         'NAME':
#         'django.contrib.auth.password_validation.NumericPasswordValidator',
#     },

# ]


# # ==========================================
# # INTERNATIONALIZATION
# # ==========================================

# LANGUAGE_CODE = 'en-us'

# TIME_ZONE = 'UTC'

# USE_I18N = True

# USE_TZ = True


# # ==========================================
# # STATIC FILES
# # ==========================================

# STATIC_URL = '/static/'

# STATIC_ROOT = BASE_DIR / 'staticfiles'

# STATICFILES_DIRS = [
#     BASE_DIR / 'static',
# ]


# STORAGES = {

#     "default": {

#         "BACKEND":
#         "django.core.files.storage.FileSystemStorage",

#     },

#     "staticfiles": {

#         "BACKEND":
#         "whitenoise.storage.CompressedManifestStaticFilesStorage",

#     },

# }


# # ==========================================
# # MEDIA FILES
# # ==========================================

# MEDIA_URL = '/media/'

# MEDIA_ROOT = BASE_DIR / 'media'


# # ==========================================
# # DJANGO REST FRAMEWORK
# # ==========================================

# REST_FRAMEWORK = {

#     'DEFAULT_AUTHENTICATION_CLASSES': [

#         'rest_framework.authentication.SessionAuthentication',

#     ],

#     'DEFAULT_PERMISSION_CLASSES': [

#         'rest_framework.permissions.IsAuthenticated',

#     ],

# }


# # ==========================================
# # CORS SETTINGS
# # ==========================================

# CORS_ALLOWED_ORIGINS = [

#     'http://localhost:5173',

#     'http://127.0.0.1:5173',

#     'https://vijiproject-one.vercel.app',

# ]

# CORS_ALLOW_CREDENTIALS = True


# # ==========================================
# # CSRF SETTINGS
# # ==========================================

# CSRF_TRUSTED_ORIGINS = [

#     'http://localhost:5173',

#     'http://127.0.0.1:5173',

#     'https://vijiproject-one.vercel.app',

#     'https://viji-django-latest.onrender.com',

# ]


# # ==========================================
# # CSRF COOKIE SETTINGS
# # ==========================================

# CSRF_COOKIE_NAME = 'csrftoken'

# CSRF_COOKIE_HTTPONLY = False

# CSRF_COOKIE_SAMESITE = 'None'

# CSRF_COOKIE_SECURE = not DEBUG


# # ==========================================
# # SESSION COOKIE SETTINGS
# # ==========================================

# SESSION_COOKIE_NAME = 'sessionid'

# SESSION_COOKIE_HTTPONLY = True

# SESSION_COOKIE_SAMESITE = 'None'

# SESSION_COOKIE_SECURE = not DEBUG


# # ==========================================
# # CUSTOM USER MODEL
# # ==========================================

# AUTH_USER_MODEL = 'authenticate.User'


# # ==========================================
# # DEFAULT PRIMARY KEY
# # ==========================================

# DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

from pathlib import Path
import os

import dj_database_url
from decouple import config
from dotenv import load_dotenv


# ==========================================
# BASE DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / '.env')


# ==========================================
# SECURITY SETTINGS
# ==========================================

DEBUG = 'RENDER' not in os.environ

if DEBUG:
    SECRET_KEY = os.environ.get(
        'SECRET_KEY',
        'django-local-development-key'
    )
else:
    SECRET_KEY = os.environ['SECRET_KEY']


ALLOWED_HOSTS = [
    'viji-django-latest.onrender.com',
    'localhost',
    '127.0.0.1',
]


# ==========================================
# INSTALLED APPLICATIONS
# ==========================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'django_bootstrap5',

    'Inventory',
    'ordermanagement',
    'authenticate',

    'rest_framework',
    'rest_framework_simplejwt',

    'corsheaders',
]


# ==========================================
# MIDDLEWARE
# ==========================================

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',

    'corsheaders.middleware.CorsMiddleware',

    'whitenoise.middleware.WhiteNoiseMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',

    'django.middleware.common.CommonMiddleware',

    'django.middleware.csrf.CsrfViewMiddleware',

    'django.contrib.auth.middleware.AuthenticationMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',

    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ==========================================
# URL CONFIGURATION
# ==========================================

ROOT_URLCONF = 'myproject.urls'


# ==========================================
# TEMPLATES
# ==========================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        'DIRS': [],

        'APP_DIRS': True,

        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ==========================================
# WSGI
# ==========================================

WSGI_APPLICATION = 'myproject.wsgi.application'


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

if os.environ.get('DATABASE_URL'):

    DATABASES = {
        'default': dj_database_url.config(
            conn_max_age=600,
            ssl_require=True
        )
    }

else:

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'django',
            'USER': 'root',
            'PASSWORD': 'root',
            'HOST': 'localhost',
            'PORT': '3307',
        }
    }


# ==========================================
# PASSWORD VALIDATION
# ==========================================

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME':
        'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME':
        'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME':
        'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME':
        'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ==========================================
# INTERNATIONALIZATION
# ==========================================

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# ==========================================
# STATIC FILES
# ==========================================

STATIC_URL = '/static/'

STATIC_ROOT = BASE_DIR / 'staticfiles'

STATICFILES_DIRS = [
    BASE_DIR / 'static',
]


# ==========================================
# STORAGE SETTINGS
# ==========================================

STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },

    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}


# ==========================================
# MEDIA FILES
# ==========================================

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR / 'media'


# ==========================================
# DJANGO REST FRAMEWORK
# ==========================================

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
    ],

    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}


# ==========================================
# CORS SETTINGS
# ==========================================

CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',
    'http://127.0.0.1:5173',
    'https://vijiproject-one.vercel.app',
]

CORS_ALLOW_CREDENTIALS = True


# ==========================================
# CSRF SETTINGS
# ==========================================

CSRF_TRUSTED_ORIGINS = [
    'https://vijiproject-one.vercel.app',
]

CSRF_COOKIE_NAME = 'csrftoken'

CSRF_COOKIE_HTTPONLY = False

CSRF_COOKIE_SAMESITE = 'None' if not DEBUG else 'Lax'

CSRF_COOKIE_SECURE = not DEBUG


# ==========================================
# SESSION COOKIE SETTINGS
# ==========================================

SESSION_COOKIE_NAME = 'sessionid'

SESSION_COOKIE_HTTPONLY = True

SESSION_COOKIE_SAMESITE = 'None' if not DEBUG else 'Lax'

SESSION_COOKIE_SECURE = not DEBUG


# ==========================================
# CUSTOM USER MODEL
# ==========================================

AUTH_USER_MODEL = 'authenticate.User'


# ==========================================
# DEFAULT PRIMARY KEY
# ==========================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
