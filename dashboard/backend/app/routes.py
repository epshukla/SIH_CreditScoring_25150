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
    """Get list of beneficiaries with pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        risk_filter = request.args.get('risk_segment', None)

        beneficiaries = credit_service.get_beneficiaries(page, per_page, risk_filter)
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
