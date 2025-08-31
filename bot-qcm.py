import logging
import json
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Configuration du logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Remplacez par votre token de bot Telegram
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# Base de données des questions QCM
QCM_DATA = {
    "qcm_botanique": {
        "titre": "QCM de Botanique",
        "questions": [
            {
                "numero": 1,
                "question": "Un chaume est une tige :",
                "options": {
                    "a": "à croissance horizontale",
                    "b": "tubérisée",
                    "c": "à entrenœuds creux",
                    "d": "à entrenœuds longs",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["c"],
                "explication": "Un chaume est une tige creuse caractéristique des graminées (comme le blé, l'orge)"
            },
            {
                "numero": 2,
                "question": "Un Cladode est :",
                "options": {
                    "a": "Un organe de l'appareil végétatif",
                    "b": "Un organe de l'appareil reproducteur",
                    "c": "Une tige",
                    "d": "Une feuille",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["a", "c"],
                "explication": "Un cladode est un organe de l'appareil végétatif et c'est une tige modifiée qui assure la fonction photosynthétique"
            },
            {
                "numero": 3,
                "question": "Une plante acaule est une plante :",
                "options": {
                    "a": "à entre-nœuds longs",
                    "b": "à entre-nœuds très longs",
                    "c": "à entre-nœuds très courts",
                    "d": "à entre-nœuds absents",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["c"],
                "explication": "Une plante acaule a des entre-nœuds très courts, donnant l'impression d'absence de tige"
            },
            {
                "numero": 4,
                "question": "Un capitule est :",
                "options": {
                    "a": "un ensemble d'épis",
                    "b": "un axe à fleurs pédonculées",
                    "c": "une inflorescence définie",
                    "d": "une inflorescence indéfinie",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["d"],
                "explication": "Un capitule est une inflorescence indéfinie où les fleurs sont sessiles sur un réceptacle élargi"
            },
            {
                "numero": 5,
                "question": "Les stolons sont des tiges :",
                "options": {
                    "a": "à entre-nœuds absents",
                    "b": "à entre-nœuds longs",
                    "c": "à croissance horizontale",
                    "d": "à croissance verticale",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["b", "c"],
                "explication": "Les stolons sont des tiges à entre-nœuds longs et à croissance horizontale permettant la reproduction végétative"
            },
            {
                "numero": 6,
                "question": "Un phyllode est :",
                "options": {
                    "a": "un organe de l'appareil végétatif",
                    "b": "un organe de l'appareil reproducteur",
                    "c": "un pétiole",
                    "d": "une feuille",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["a", "c"],
                "explication": "Un phyllode est un organe de l'appareil végétatif et c'est un pétiole élargi et aplati qui remplace le limbe foliaire"
            },
            {
                "numero": 7,
                "question": "Chez les dicotylédones, le mésophylle est :",
                "options": {
                    "a": "homogène",
                    "b": "hétérogène (pallisadique + lacuneux)",
                    "c": "absent",
                    "d": "seulement pallisadique",
                    "e": "seulement lacuneux"
                },
                "reponse_correcte": ["b"],
                "explication": "Le mésophylle des dicotylédones est hétérogène avec un parenchyme palissadique et lacuneux"
            },
            {
                "numero": 8,
                "question": "Un androcée didyname est formé de :",
                "options": {
                    "a": "6 étamines",
                    "b": "4 étamines",
                    "c": "4 verticilles d'étamines",
                    "d": "2 étamines grandes et 2 petites",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["b", "d"],
                "explication": "Un androcée didyname est formé de 4 étamines dont 2 grandes et 2 petites"
            },
            {
                "numero": 9,
                "question": "Les chatons sont des inflorescences :",
                "options": {
                    "a": "définies",
                    "b": "à fleurs bisexuées",
                    "c": "à fleurs unisexuées",
                    "d": "indéfinies",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["c", "d"],
                "explication": "Les chatons sont des inflorescences indéfinies à fleurs unisexuées (mâles ou femelles séparément)"
            },
            {
                "numero": 10,
                "question": "Une hampe florale est un :",
                "options": {
                    "a": "pétiole ramifié",
                    "b": "axe inflorescentiel",
                    "c": "pédoncule floral",
                    "d": "rachis",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["b"],
                "explication": "Une hampe florale est un axe inflorescentiel partant directement de la base de la plante"
            },
            {
                "numero": 11,
                "question": "Dans le métabolisme primaire les réactions biochimiques sont :",
                "options": {
                    "a": "des réactions d'anabolisme et catabolisme",
                    "b": "spécifiques à certaines espèces",
                    "c": "les métabolites ont une structure chimique complexe",
                    "d": "communes à toutes les espèces",
                    "e": "Uniquement les réponses a, d sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Le métabolisme primaire inclut anabolisme/catabolisme et est commun à toutes les espèces"
            },
            {
                "numero": 12,
                "question": "Les protéines végétales :",
                "options": {
                    "a": "Métabolites primaires composés de H, C, O, N",
                    "b": "acides aminés",
                    "c": "la structure quaternaire est maintenue par les liaisons peptidiques",
                    "d": "peuvent avoir des propriétés édulcorantes",
                    "e": "Uniquement les réponses a, b sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Les protéines sont des métabolites primaires (H,C,O,N) formées d'acides aminés"
            },
            {
                "numero": 13,
                "question": "Les glucides :",
                "options": {
                    "a": "Métabolites secondaires",
                    "b": "Hydrates de carbone",
                    "c": "produits majoritairement par la photosynthèse",
                    "d": "l'amidon est leur forme de réserve chez les végétaux",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["b", "c", "d"],
                "explication": "Les glucides sont des hydrates de carbone produits par la photosynthèse, et l'amidon est leur forme de réserve chez les végétaux"
            },
            {
                "numero": 14,
                "question": "Les lipides d'origine végétale :",
                "options": {
                    "a": "Métabolites primaires",
                    "b": "représentent un groupe composé",
                    "c": "insolubles dans les solvants organiques et apolaires",
                    "d": "Les triglycérides sont leur forme de réserve",
                    "e": "Aucune réponse n'est juste"
                },
                "reponse_correcte": ["a", "b", "d"],
                "explication": "Les lipides sont des métabolites primaires, représentent un groupe composé et les triglycérides sont leur forme de réserve"
            },
            {
                "numero": 15,
                "question": "La paroi cellulosique :",
                "options": {
                    "a": "est caractéristique des cellules animales",
                    "b": "est composée de cellulose",
                    "c": "peut subir des modifications secondaires",
                    "d": "contient des hémicelluloses",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["b", "d"],
                "explication": "La paroi cellulosique est composée de cellulose et contient des hémicelluloses"
            },
            {
                "numero": 16,
                "question": "Les alcaloïdes :",
                "options": {
                    "a": "sont des métabolites primaires",
                    "b": "sont des métabolites secondaires",
                    "c": "sont des substances azotées",
                    "d": "ont un goût amer",
                    "e": "Uniquement les réponses b, c, d sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Les alcaloïdes sont des métabolites secondaires azotés au goût amer"
            },
            {
                "numero": 17,
                "question": "Les tanins :",
                "options": {
                    "a": "sont des substances phénoliques",
                    "b": "ont un pouvoir astringent",
                    "c": "précipitent les protéines",
                    "d": "sont présents dans l'écorce du chêne",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les affirmations sur les tanins sont correctes"
            },
            {
                "numero": 18,
                "question": "Les hétérosides :",
                "options": {
                    "a": "sont constitués d'une partie osidique",
                    "b": "sont constitués d'une partie non osidique",
                    "c": "sont appelés aussi glycosides",
                    "d": "sont présents uniquement chez les animaux",
                    "e": "Uniquement les réponses a, b, c sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Les hétérosides ont une partie osidique et non-osidique, appelés glycosides"
            },
            {
                "numero": 19,
                "question": "Les huiles essentielles :",
                "options": {
                    "a": "sont volatiles",
                    "b": "sont odorantes",
                    "c": "sont des substances terpéniques",
                    "d": "sont obtenues par distillation à la vapeur d'eau",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les caractéristiques des huiles essentielles sont correctes"
            },
            {
                "numero": 20,
                "question": "Les gommes et mucilages :",
                "options": {
                    "a": "sont des polysaccharides",
                    "b": "sont solubles dans l'eau",
                    "c": "sont produits par certaines plantes",
                    "d": "ont un rôle de réserve",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les affirmations sur les gommes et mucilages sont correctes"
            },
            {
                "numero": 21,
                "question": "La photosynthèse est :",
                "options": {
                    "a": "un processus catabolique",
                    "b": "un processus anabolique",
                    "c": "une réaction de dégradation",
                    "d": "une réaction de synthèse",
                    "e": "Uniquement les réponses b, d sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "La photosynthèse est un processus anabolique (synthèse) de molécules complexes"
            },
            {
                "numero": 22,
                "question": "La respiration cellulaire :",
                "options": {
                    "a": "est un processus catabolique",
                    "b": "consomme du dioxygène",
                    "c": "produit du dioxyde de carbone",
                    "d": "fournit de l'énergie sous forme d'ATP",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les caractéristiques de la respiration cellulaire sont correctes"
            },
            {
                "numero": 23,
                "question": "Les Spermaphytes (phanérogames) comprennent :",
                "options": {
                    "a": "Tous les Gymnospermes, y compris les Ginkgoopsides et les Cycadopsides, ainsi que les Angiospermes",
                    "b": "Une partie des Gymnospermes (sauf les Ginkgoopsides et les Cycadopsides) et tous les Angiospermes",
                    "c": "Exclusivement les Angiospermes, car ce sont les seuls végétaux à produire des graines",
                    "d": "Les Bryophytes et les Ptéridophytes, puisqu'ils possèdent aussi une reproduction sexuée",
                    "e": "Les Gymnospermes au sens strict, c'est-à-dire seulement les Coniférophytes, sans les Angiospermes"
                },
                "reponse_correcte": ["b"],
                "explication": "Les Spermaphytes comprennent une partie des Gymnospermes (sauf les Ginkgoopsides et les Cycadopsides) et tous les Angiospermes"
            },
            {
                "numero": 24,
                "question": "Les Bryophytes :",
                "options": {
                    "a": "sont des plantes vasculaires",
                    "b": "sont des plantes non vasculaires",
                    "c": "comprennent les mousses",
                    "d": "sont des plantes thallophytes",
                    "e": "Uniquement les réponses b, c, d sont justes"
                },
                "reponse_correcte": ["b", "c"],
                "explication": "Les Bryophytes sont des plantes non vasculaires et comprennent les mousses"
            },
            {
                "numero": 25,
                "question": "Les Ptéridophytes :",
                "options": {
                    "a": "sont des plantes angiophytes",
                    "b": "sont des plantes cystophytes",
                    "c": "comprennent les fougères",
                    "d": "sont des plantes cryptogames vasculaires",
                    "e": "Uniquement les réponses b, c, d sont justes"
                },
                "reponse_correcte": ["a", "c", "d"],
                "explication": "Les Ptéridophytes sont des plantes angiophytes, comprennent les fougères et sont des plantes cryptogames vasculaires"
            },
            {
                "numero": 26,
                "question": "Les Gymnospermes :",
                "options": {
                    "a": "sont des plantes à fleurs",
                    "b": "sont des plantes à ovules nus",
                    "c": "comprennent les conifères",
                    "d": "produisent des graines nues",
                    "e": "Uniquement les réponses b, c, d sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Les Gymnospermes ont des ovules nus, incluent les conifères et produisent des graines nues"
            },
            {
                "numero": 27,
                "question": "Les Angiospermes :",
                "options": {
                    "a": "sont des plantes à fleurs",
                    "b": "possèdent des ovules enfermés dans l'ovaire",
                    "c": "comprennent les Monocotylédones et Dicotylédones",
                    "d": "produisent des fruits",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les caractéristiques des Angiospermes sont correctes"
            },
            {
                "numero": 28,
                "question": "Les Monocotylédones :",
                "options": {
                    "a": "ont une racine fasciculée",
                    "b": "ont des nervures foliaires parallèles",
                    "c": "possèdent un seul cotylédon",
                    "d": "ont un faisceau criblo-vasculaire dispersé",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les caractéristiques des Monocotylédones sont correctes"
            },
            {
                "numero": 29,
                "question": "Les Dicotylédones :",
                "options": {
                    "a": "possèdent deux cotylédons",
                    "b": "ont une racine pivotante",
                    "c": "ont des nervures foliaires réticulées",
                    "d": "ont un faisceau criblo-vasculaire disposé en cercle",
                    "e": "Toutes les réponses sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Toutes les caractéristiques des Dicotylédones sont correctes"
            },
            {
                "numero": 30,
                "question": "Les Champignons :",
                "options": {
                    "a": "sont des végétaux chlorophylliens",
                    "b": "sont hétérotrophes",
                    "c": "se reproduisent par spores",
                    "d": "comprennent les levures et les moisissures",
                    "e": "Uniquement les réponses b, c, d sont justes"
                },
                "reponse_correcte": ["e"],
                "explication": "Les champignons sont hétérotrophes, se reproduisent par spores et incluent levures et moisissures"
            }
        ]
    }
}

# Stockage des sessions utilisateurs
user_sessions = {}

class QuizSession:
    def __init__(self, user_id):
        self.user_id = user_id
        self.current_question = 0
        self.score = 0
        self.total_questions = len(QCM_DATA["qcm_botanique"]["questions"])
        self.user_answers = []
        self.questions_order = list(range(self.total_questions))
        random.shuffle(self.questions_order)
    
    def get_current_question(self):
        if self.current_question < self.total_questions:
            question_index = self.questions_order[self.current_question]
            return QCM_DATA["qcm_botanique"]["questions"][question_index]
        return None
    
    def answer_question(self, selected_options):
        current_q = self.get_current_question()
        if not current_q:
            return False
        
        # Convertir les options sélectionnées en liste si ce n'est pas déjà fait
        if isinstance(selected_options, str):
            selected_options = [selected_options]
        
        # Vérifier si la réponse est correcte
        correct_answers = set(current_q["reponse_correcte"])
        user_answers = set(selected_options)
        
        is_correct = correct_answers == user_answers
        
        # Enregistrer la réponse de l'utilisateur
        self.user_answers.append({
            "question": current_q["question"],
            "user_answer": selected_options,
            "correct_answer": current_q["reponse_correcte"],
            "is_correct": is_correct,
            "explication": current_q["explication"]
        })
        
        if is_correct:
            self.score += 1
        
        self.current_question += 1
        return is_correct
    
    def get_results(self):
        percentage = (self.score / self.total_questions) * 100
        return {
            "score": self.score,
            "total": self.total_questions,
            "percentage": percentage,
            "answers": self.user_answers
        }

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Commande pour démarrer le bot"""
    user_id = update.effective_user.id
    
    # Initialiser une nouvelle session de quiz
    user_sessions[user_id] = QuizSession(user_id)
    
    welcome_message = f"""
🌿 Bienvenue dans le **QCM de Botanique** ! 🌿

Ce quiz contient {len(QCM_DATA["qcm_botanique"]["questions"])} questions sur la botanique.

📝 **Instructions :**
• Certaines questions peuvent avoir plusieurs bonnes réponses
• Lisez attentivement chaque question
• Cliquez sur les boutons pour sélectionner vos réponses
• Vous recevrez une explication après chaque question

Êtes-vous prêt à commencer ?
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 Commencer le Quiz", callback_data="start_quiz")],
        [InlineKeyboardButton("📊 Voir les statistiques", callback_data="stats")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        welcome_message,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def show_question(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int):
    """Afficher la question actuelle"""
    if user_id not in user_sessions:
        await update.callback_query.message.reply_text("⚠️ Session expirée. Tapez /start pour recommencer.")
        return
    
    session = user_sessions[user_id]
    question = session.get_current_question()
    
    if not question:
        await show_results(update, context, user_id)
        return
    
    # Préparer le texte de la question
    question_text = f"""
**Question {session.current_question + 1}/{session.total_questions}**

❓ {question['question']}

Sélectionnez la ou les bonnes réponses :
"""
    
    # Créer les boutons pour les options
    keyboard = []
    for option_key, option_text in question['options'].items():
        keyboard.append([InlineKeyboardButton(
            f"{option_key.upper()}) {option_text}", 
            callback_data=f"option_{option_key}"
        )])
    
    # Ajouter un bouton pour valider (pour les questions à choix multiples)
    keyboard.append([InlineKeyboardButton("✅ Valider ma réponse", callback_data="validate_answer")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.edit_message_text(
            question_text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(
            question_text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )

# Stockage temporaire des réponses en cours de sélection
temp_answers = {}

async def handle_option_selection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Gérer la sélection des options"""
    query = update.callback_query
    user_id = update.effective_user.id
    
    if user_id not in user_sessions:
        await query.answer("⚠️ Session expirée. Tapez /start pour recommencer.")
        return
    
    # Initialiser les réponses temporaires si nécessaire
    if user_id not in temp_answers:
        temp_answers[user_id] = set()
    
    # Extraire l'option sélectionnée
    option = query.data.split("_")[1]
    
    # Ajouter ou retirer l'option
    if option in temp_answers[user_id]:
        temp_answers[user_id].remove(option)
        await query.answer(f"Option {option.upper()} désélectionnée")
    else:
        temp_answers[user_id].add(option)
        await query.answer(f"Option {option.upper()} sélectionnée")
    
    # Mettre à jour l'affichage pour montrer les sélections
    session = user_sessions[user_id]
    question = session.get_current_question()
    
    selected_options = temp_answers[user_id]
    question_text = f"""
**Question {session.current_question + 1}/{session.total_questions}**

❓ {question['question']}

Sélectionnez la ou les bonnes réponses :
"""
    
    if selected_options:
        selected_list = ", ".join([opt.upper() for opt in sorted(selected_options)])
        question_text += f"\n🎯 **Sélectionnées :** {selected_list}"
    
    # Créer les boutons avec indication visuelle des sélections
    keyboard = []
    for option_key, option_text in question['options'].items():
        button_text = f"{option_key.upper()}) {option_text}"
        if option_key in selected_options:
            button_text = f"✅ {button_text}"
        
        keyboard.append([InlineKeyboardButton(
            button_text, 
            callback_data=f"option_{option_key}"
        )])
    
    # Bouton de validation
    keyboard.append([InlineKeyboardButton("✅ Valider ma réponse", callback_data="validate_answer")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        question_text,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def validate_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Valider la réponse de l'utilisateur"""
    query = update.callback_query
    user_id = update.effective_user.id
    
    if user_id not in user_sessions:
        await query.answer("⚠️ Session expirée. Tapez /start pour recommencer.")
        return
    
    if user_id not in temp_answers or not temp_answers[user_id]:
        await query.answer("⚠️ Veuillez sélectionner au moins une réponse.")
        return
    
    session = user_sessions[user_id]
    selected_options = list(temp_answers[user_id])
    
    # Valider la réponse
    is_correct = session.answer_question(selected_options)
    
    # Nettoyer les réponses temporaires
    temp_answers[user_id] = set()
    
    # Préparer le message de feedback
    current_answer_info = session.user_answers[-1]
    correct_options = ", ".join([opt.upper() for opt in sorted(current_answer_info["correct_answer"])])
    user_options = ", ".join([opt.upper() for opt in sorted(selected_options)])
    
    if is_correct:
        feedback = f"✅ **Correct !** 🎉\n\n"
    else:
        feedback = f"❌ **Incorrect** 😞\n\n"
        feedback += f"🔹 **Votre réponse :** {user_options}\n"
        feedback += f"🔹 **Bonne réponse :** {correct_options}\n\n"
    
    feedback += f"💡 **Explication :** {current_answer_info['explication']}\n\n"
    feedback += f"📊 **Score actuel :** {session.score}/{session.current_question}"
    
    # Bouton pour continuer
    if session.current_question < session.total_questions:
        keyboard = [[InlineKeyboardButton("➡️ Question suivante", callback_data="next_question")]]
    else:
        keyboard = [[InlineKeyboardButton("🏁 Voir les résultats", callback_data="show_results")]]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        feedback,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def show_results(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int):
    """Afficher les résultats finaux"""
    if user_id not in user_sessions:
        await update.callback_query.message.reply_text("⚠️ Session expirée. Tapez /start pour recommencer.")
        return
    
    session = user_sessions[user_id]
    results = session.get_results()
    
    # Déterminer le niveau de performance
    percentage = results["percentage"]
    if percentage >= 80:
        performance = "🏆 Excellent !"
        emoji = "🌟"
    elif percentage >= 60:
        performance = "👍 Bien !"
        emoji = "👏"
    elif percentage >= 40:
        performance = "📚 À améliorer"
        emoji = "💪"
    else:
        performance = "📖 Révisions nécessaires"
        emoji = "🔄"
    
    results_text = f"""
🎯 **RÉSULTATS FINAUX** 🎯

{emoji} **{performance}**

📊 **Score :** {results["score"]}/{results["total"]} ({percentage:.1f}%)

📝 **Détail des réponses :**
"""
    
    # Ajouter le détail des réponses (limité pour éviter des messages trop longs)
    for i, answer in enumerate(results["answers"][:10]):  # Limiter à 10 premières questions
        status = "✅" if answer["is_correct"] else "❌"
        results_text += f"\n{status} **Q{i+1}:** "
        if not answer["is_correct"]:
            user_ans = ", ".join([opt.upper() for opt in answer["user_answer"]])
            correct_ans = ", ".join([opt.upper() for opt in answer["correct_answer"]])
            results_text += f"Vous: {user_ans} | Correct: {correct_ans}"
        else:
            results_text += "Correct"
    
    if len(results["answers"]) > 10:
        results_text += f"\n\n... et {len(results['answers']) - 10} autres questions"
    
    results_text += f"""

🎓 **Recommandations :**
"""
    
    if percentage >= 80:
        results_text += "Félicitations ! Vous maîtrisez bien la botanique ! 🌿"
    elif percentage >= 60:
        results_text += "Bon travail ! Continuez à approfondir vos connaissances. 📚"
    else:
        results_text += "N'hésitez pas à réviser les notions de base et à refaire le quiz. 💪"
    
    # Boutons d'action
    keyboard = [
        [InlineKeyboardButton("🔄 Recommencer le quiz", callback_data="restart_quiz")],
        [InlineKeyboardButton("📋 Révisions détaillées", callback_data="detailed_review")],
        [InlineKeyboardButton("📊 Menu principal", callback_data="main_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.edit_message_text(
            results_text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(
            results_text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )

async def detailed_review(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Afficher une révision détaillée des erreurs"""
    query = update.callback_query
    user_id = update.effective_user.id
    
    if user_id not in user_sessions:
        await query.answer("⚠️ Session expirée. Tapez /start pour recommencer.")
        return
    
    session = user_sessions[user_id]
    results = session.get_results()
    
    # Filtrer seulement les mauvaises réponses
    wrong_answers = [answer for answer in results["answers"] if not answer["is_correct"]]
    
    if not wrong_answers:
        review_text = "🎉 **Parfait !** Vous n'avez fait aucune erreur ! 🌟"
        keyboard = [[InlineKeyboardButton("🔄 Nouveau quiz", callback_data="restart_quiz")]]
    else:
        review_text = f"""
📚 **RÉVISION DES ERREURS** 📚

Voici les questions où vous vous êtes trompé(e) :

"""
        
        for i, answer in enumerate(wrong_answers[:5]):  # Limiter à 5 erreurs max
            user_ans = ", ".join([opt.upper() for opt in answer["user_answer"]])
            correct_ans = ", ".join([opt.upper() for opt in answer["correct_answer"]])
            
            review_text += f"""
❌ **Erreur {i+1} :**
**Question :** {answer['question']}
**Votre réponse :** {user_ans}
**Bonne réponse :** {correct_ans}
**💡 Explication :** {answer['explication']}

---
"""
        
        if len(wrong_answers) > 5:
            review_text += f"\n... et {len(wrong_answers) - 5} autres erreurs à réviser."
        
        keyboard = [
            [InlineKeyboardButton("🔄 Recommencer", callback_data="restart_quiz")],
            [InlineKeyboardButton("📊 Retour aux résultats", callback_data="show_results")]
        ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        review_text,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Gestionnaire principal des callbacks"""
    query = update.callback_query
    user_id = update.effective_user.id
    data = query.data
    
    await query.answer()  # Acquitter le callback
    
    if data == "start_quiz":
        await show_question(update, context, user_id)
    
    elif data.startswith("option_"):
        await handle_option_selection(update, context)
    
    elif data == "validate_answer":
        await validate_answer(update, context)
    
    elif data == "next_question":
        await show_question(update, context, user_id)
    
    elif data == "show_results":
        await show_results(update, context, user_id)
    
    elif data == "detailed_review":
        await detailed_review(update, context)
    
    elif data == "restart_quiz":
        # Redémarrer une nouvelle session
        user_sessions[user_id] = QuizSession(user_id)
        temp_answers[user_id] = set()  # Nettoyer les réponses temporaires
        await show_question(update, context, user_id)
    
    elif data == "main_menu" or data == "stats":
        await show_main_menu(update, context)

async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Afficher le menu principal avec statistiques"""
    menu_text = f"""
🌿 **QCM de Botanique** 🌿

📖 **Informations sur le quiz :**
• {len(QCM_DATA["qcm_botanique"]["questions"])} questions de botanique
• Questions à choix multiples
• Explications détaillées
• Score et révisions personnalisées

🎯 **Sujets couverts :**
• Morphologie végétale (tiges, feuilles, racines)
• Métabolisme primaire et secondaire
• Classification des végétaux
• Anatomie et physiologie végétale
• Substances actives des plantes

Que souhaitez-vous faire ?
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 Commencer un nouveau quiz", callback_data="restart_quiz")],
        [InlineKeyboardButton("❓ Instructions", callback_data="instructions")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.edit_message_text(
            menu_text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(
            menu_text,
            parse_mode='Markdown',
            reply_markup=reply_markup
        )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Commande d'aide"""
    help_text = """
🆘 **AIDE - QCM de Botanique**

**📋 Commandes disponibles :**
• `/start` - Démarrer le bot et commencer un quiz
• `/help` - Afficher cette aide
• `/menu` - Retourner au menu principal

**🎮 Comment utiliser le bot :**
1️⃣ Tapez `/start` pour commencer
2️⃣ Cliquez sur "Commencer le Quiz"
3️⃣ Lisez attentivement chaque question
4️⃣ Sélectionnez une ou plusieurs réponses
5️⃣ Cliquez sur "Valider ma réponse"
6️⃣ Consultez l'explication et continuez

**💡 Conseils :**
• Certaines questions ont plusieurs bonnes réponses
• Prenez votre temps pour bien lire
• Les explications vous aideront à apprendre
• Vous pouvez recommencer le quiz autant de fois que vous voulez

**🔧 Problèmes techniques :**
Si le bot ne répond pas, tapez `/start` pour redémarrer.
"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Commande pour retourner au menu"""
    await show_main_menu(update, context)

def main():
    """Fonction principale pour lancer le bot"""
    # Créer l'application
    application = Application.builder().token("8314357174:AAFt_Io7lg8vwsLOweV2EokYo35-EHOX-XQ").build()
    
    # Ajouter les gestionnaires de commandes
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("menu", menu_command))
    
    # Ajouter le gestionnaire de callbacks
    application.add_handler(CallbackQueryHandler(callback_handler))
    
    # Démarrer le bot
    print("🤖 Bot QCM Botanique démarré...")
    print("🔧 Appuyez sur Ctrl+C pour arrêter")
    
    # Lancer le bot en mode polling
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
