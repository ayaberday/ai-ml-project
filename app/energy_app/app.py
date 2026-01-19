"""
Flask application for building energy classification.
"""

from flask import Flask, render_template, request, jsonify
import sys
import traceback

# Import custom modules
from models.predictor import EnergyPredictor
from utils.validators import BuildingDataValidator, ValidationError

app = Flask(__name__)

# Initialize predictor and validator
predictor = EnergyPredictor()
validator = BuildingDataValidator()


@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Main route for the energy classification form.
    Handles both GET (display form) and POST (process prediction) requests.
    """
    classe_energetique = None
    error_message = None
    form_data = {}
    
    if request.method == 'POST':
        try:
            # Extract form data
            form_data = {
                'surface_area': request.form.get('surface_area'),
                'wall_area': request.form.get('wall_area'),
                'roof_area': request.form.get('roof_area'),
                'glazing_area': request.form.get('glazing_area'),
                'height': request.form.get('height'),
                'compactness': request.form.get('compactness'),
                'orientation': request.form.get('orientation')
            }
            
            # Validate data
            is_valid, errors = validator.validate(form_data)
            
            if not is_valid:
                error_message = "Erreur de validation : " + "; ".join(errors)
            else:
                # Normalize data to floats
                normalized_data = validator.normalize_data(form_data)
                
                # Make prediction
                classe_energetique = predictor.predict(normalized_data)
                # Convert to string for display (0, 1, or 2)
                classe_energetique = str(classe_energetique)
                print(f"✅ Prédiction effectuée: {classe_energetique}")  # Debug
        
        except ValidationError as e:
            error_message = f"Erreur de validation : {str(e)}"
        except Exception as e:
            # Log the error for debugging
            error_message = "Une erreur est survenue lors du calcul. Veuillez réessayer."
            print(f"Error: {str(e)}", file=sys.stderr)
            traceback.print_exc()
    
    return render_template(
        'index.html',
        classe_energetique=classe_energetique,
        error_message=error_message,
        form_data=form_data
    )


@app.route('/api/predict', methods=['GET', 'POST'])
def api_predict():
    """
    API endpoint for energy classification prediction.
    GET: Returns API documentation page
    POST: Accepts JSON data and returns JSON response or HTML page.
    """
    if request.method == 'GET':
        # Return API documentation page
        return render_template('api_predict.html')
    
    # POST request handling
    try:
        # Check if request wants JSON or HTML
        wants_json = request.is_json or request.args.get('format') == 'json'
        
        # Get JSON data
        if request.is_json:
            data = request.get_json()
        else:
            # Fallback to form data
            data = request.form.to_dict()
        
        # Validate data
        is_valid, errors = validator.validate(data)
        
        if not is_valid:
            if wants_json:
                return jsonify({
                    'success': False,
                    'error': 'Validation error',
                    'errors': errors
                }), 400
            else:
                return render_template('api_predict.html', 
                                     error_message="Erreur de validation: " + "; ".join(errors))
        
        # Normalize data
        normalized_data = validator.normalize_data(data)
        
        # Make prediction
        energy_class = predictor.predict(normalized_data)
        energy_class_str = str(energy_class)
        
        if wants_json:
            return jsonify({
                'success': True,
                'energy_class': energy_class,
                'data': normalized_data
            })
        else:
            # Return HTML page with result
            return render_template('api_predict.html',
                                 success=True,
                                 energy_class=energy_class_str,
                                 input_data=normalized_data)
    
    except ValidationError as e:
        wants_json = request.is_json or request.args.get('format') == 'json'
        if wants_json:
            return jsonify({
                'success': False,
                'error': 'Validation error',
                'message': str(e)
            }), 400
        else:
            return render_template('api_predict.html', error_message=str(e))
    except Exception as e:
        wants_json = request.is_json or request.args.get('format') == 'json'
        if wants_json:
            return jsonify({
                'success': False,
                'error': 'Internal server error',
                'message': str(e)
            }), 500
        else:
            return render_template('api_predict.html', 
                                 error_message=f"Erreur serveur: {str(e)}")


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    import os
    
    # Check if JSON format is requested
    if request.args.get('format') == 'json':
        return jsonify({
            'status': 'ok',
            'service': 'energy_classification',
            'version': '1.0.0',
            'endpoints': {
                '/': 'Main application interface',
                '/api/predict': 'API endpoint for predictions',
                '/health': 'Health check endpoint',
                '/admin': 'Admin panel for backend information'
            }
        }), 200
    
    # Return HTML page
    model_exists = os.path.exists(os.path.join('models', 'svm_model.pkl'))
    
    return render_template('health.html',
                         status='ok',
                         service='energy_classification',
                         version='1.0.0',
                         model_loaded=model_exists,
                         endpoints={
                             '/': 'Main application interface',
                             '/api/predict': 'API endpoint for predictions',
                             '/health': 'Health check endpoint',
                             '/admin': 'Admin panel for backend information'
                         })


@app.route('/admin', methods=['GET'])
def admin():
    """Admin panel to view backend information."""
    import inspect
    import os
    from datetime import datetime
    
    # Get all routes
    routes = []
    for rule in app.url_map.iter_rules():
        routes.append({
            'endpoint': rule.endpoint,
            'methods': sorted(rule.methods - {'HEAD', 'OPTIONS'}),
            'path': rule.rule
        })
    
    # Get backend file structure
    backend_files = {
        'models': [],
        'utils': [],
        'root': []
    }
    
    try:
        # Models directory
        if os.path.exists('models'):
            for file in os.listdir('models'):
                if file.endswith('.py'):
                    file_path = os.path.join('models', file)
                    size = os.path.getsize(file_path)
                    mod_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                    backend_files['models'].append({
                        'name': file,
                        'size': f"{size / 1024:.2f} KB",
                        'modified': mod_time.strftime('%Y-%m-%d %H:%M:%S')
                    })
        
        # Utils directory
        if os.path.exists('utils'):
            for file in os.listdir('utils'):
                if file.endswith('.py'):
                    file_path = os.path.join('utils', file)
                    size = os.path.getsize(file_path)
                    mod_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                    backend_files['utils'].append({
                        'name': file,
                        'size': f"{size / 1024:.2f} KB",
                        'modified': mod_time.strftime('%Y-%m-%d %H:%M:%S')
                    })
        
        # Root files
        root_files = ['app.py', 'requirements.txt']
        for file in root_files:
            if os.path.exists(file):
                size = os.path.getsize(file)
                mod_time = datetime.fromtimestamp(os.path.getmtime(file))
                backend_files['root'].append({
                    'name': file,
                    'size': f"{size / 1024:.2f} KB",
                    'modified': mod_time.strftime('%Y-%m-%d %H:%M:%S')
                })
    except Exception as e:
        pass  # Continue even if file info can't be retrieved
    
    # Get function information
    functions_info = {
        'EnergyPredictor': {
            'module': 'models.predictor',
            'description': 'Predicts energy class using trained SVM model (kernel=linear, C=10)',
            'methods': ['predict', '_load_model', '_heuristic_predict']
        },
        'BuildingDataValidator': {
            'module': 'utils.validators',
            'description': 'Validates building data before prediction',
            'methods': ['validate', 'normalize_data', '_validate_logical_consistency']
        }
    }
    
    # Check if ML model exists
    model_info = {
        'model_path': os.path.join('models', 'svm_model.pkl'),
        'exists': os.path.exists(os.path.join('models', 'svm_model.pkl')),
        'type': 'SVM Linear (C=10)',
        'features': ['surface_area', 'wall_area', 'roof_area', 'glazing_area', 'height', 'compactness', 'orientation']
    }
    
    if model_info['exists']:
        try:
            model_size = os.path.getsize(model_info['model_path'])
            model_info['size'] = f"{model_size / 1024:.2f} KB"
            mod_time = datetime.fromtimestamp(os.path.getmtime(model_info['model_path']))
            model_info['modified'] = mod_time.strftime('%Y-%m-%d %H:%M:%S')
        except:
            pass
    
    return render_template('admin.html', 
                         routes=routes,
                         backend_files=backend_files,
                         functions_info=functions_info,
                         model_info=model_info,
                         app_version='1.0.0')


if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Application Flask démarrée !")
    print("📍 Accédez à : http://127.0.0.1:5000")
    print("🔍 API Endpoint : http://127.0.0.1:5000/api/predict")
    print("❤️  Health Check : http://127.0.0.1:5000/health")
    print("🔧 Admin Panel : http://127.0.0.1:5000/admin")
    print("=" * 50)
    app.run(debug=True, host='127.0.0.1', port=5000)

