"""
API routes for the credit scoring system
"""
from flask import Blueprint, jsonify, request
from app.services import CreditScoringService

api_bp = Blueprint('api', __name__)
credit_service = CreditScoringService()

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get overall statistics"""
    try:
        stats = credit_service.get_overall_stats()
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/risk-segments', methods=['GET'])
def get_risk_segments():
    """Get risk segment distribution"""
    try:
        segments = credit_service.get_risk_segments()
        return jsonify(segments), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/score', methods=['POST'])
def calculate_score():
    """Calculate credit score for a beneficiary"""
    try:
        data = request.get_json()
        score = credit_service.calculate_credit_score(data)
        return jsonify(score), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@api_bp.route('/beneficiaries', methods=['GET'])
def get_beneficiaries():
    """Get list of beneficiaries with pagination and filters"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)

        # Collect all filter parameters
        filters = {}
        if request.args.get('risk_segment'):
            filters['risk_segment'] = request.args.get('risk_segment')
        if request.args.get('gender'):
            filters['gender'] = request.args.get('gender')
        if request.args.get('loan_status'):
            filters['loan_status'] = request.args.get('loan_status')
        if request.args.get('credit_category'):
            filters['credit_category'] = request.args.get('credit_category')
        if request.args.get('credit_score_min'):
            filters['credit_score_min'] = int(request.args.get('credit_score_min'))
        if request.args.get('credit_score_max'):
            filters['credit_score_max'] = int(request.args.get('credit_score_max'))
        if request.args.get('search'):
            filters['search'] = request.args.get('search')

        beneficiaries = credit_service.get_beneficiaries(page, per_page, **filters)
        return jsonify(beneficiaries), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/beneficiaries/<int:beneficiary_id>', methods=['GET'])
def get_beneficiary_detail(beneficiary_id):
    """Get detailed information for a specific beneficiary"""
    try:
        beneficiary = credit_service.get_beneficiary_detail(beneficiary_id)
        return jsonify(beneficiary), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404

# ==================== ANALYTICS ENDPOINTS ====================

@api_bp.route('/analytics/credit-distribution', methods=['GET'])
def get_credit_distribution():
    """Get credit score distribution"""
    try:
        distribution = credit_service.get_credit_distribution()
        return jsonify(distribution), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/city-analysis', methods=['GET'])
def get_city_analysis():
    """Get city-wise analysis"""
    try:
        top_n = request.args.get('top_n', 20, type=int)
        analysis = credit_service.get_city_analysis(top_n)
        return jsonify(analysis), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/business-analysis', methods=['GET'])
def get_business_analysis():
    """Get business type analysis"""
    try:
        analysis = credit_service.get_business_analysis()
        return jsonify(analysis), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/income-distribution', methods=['GET'])
def get_income_distribution():
    """Get income distribution"""
    try:
        distribution = credit_service.get_income_distribution()
        return jsonify(distribution), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== RISK MANAGEMENT ENDPOINTS ====================

@api_bp.route('/risk/portfolio-risk', methods=['GET'])
def get_portfolio_risk():
    """Get portfolio risk metrics"""
    try:
        risk = credit_service.get_portfolio_risk()
        return jsonify(risk), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/risk/watchlist', methods=['GET'])
def get_watchlist():
    """Get high-risk beneficiaries watchlist"""
    try:
        limit = request.args.get('limit', 50, type=int)
        watchlist = credit_service.get_watchlist(limit)
        return jsonify(watchlist), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== METADATA ENDPOINTS ====================

@api_bp.route('/metadata/datasets', methods=['GET'])
def get_dataset_metadata():
    """Get dataset and model metadata for developer insights"""
    try:
        metadata = credit_service.get_metadata()
        return jsonify(metadata), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== SHAP EXPLAINABILITY ====================

@api_bp.route('/shap/<int:beneficiary_id>', methods=['GET'])
def get_shap_explanation(beneficiary_id):
    """Get SHAP explanation for a specific beneficiary"""
    try:
        explanation = credit_service.get_shap_explanation(beneficiary_id)
        return jsonify(explanation), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== MODEL INSIGHTS ====================

@api_bp.route('/model/performance', methods=['GET'])
def get_model_performance():
    """Get model performance metrics"""
    try:
        performance = credit_service.get_model_performance()
        return jsonify(performance), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/model/feature-importance', methods=['GET'])
def get_feature_importance():
    """Get feature importance from the model"""
    try:
        importance = credit_service.get_feature_importance()
        return jsonify(importance), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
