#!/usr/bin/env python3
"""
Enhanced Component Manager for Project Template Generator
Advanced component management with CLI integration and dynamic generation
"""

import os
import json
import yaml
from pathlib import Path
from typing import Dict, List, Any, Optional, Union, Tuple
try:
    from jinja2 import Environment, Template, FileSystemLoader
except ImportError as e:
    raise ImportError("jinja2 is required. Install it with: pip install jinja2") from e
from datetime import datetime

from utils.logger import get_logger
from utils.config import Config
from utils.file_handler import FileHandler
from core.component_manager import ComponentManager

class EnhancedComponentManager(ComponentManager):
    """Enhanced Component Manager with advanced features"""
    
    def __init__(self, config: Config):
        super().__init__(config)
        self.template_env = Environment(
            loader=FileSystemLoader(str(self.components_dir)),
            autoescape=False
        )
        self.component_history = []
        self.validation_rules = {}
        
    def generate_dynamic_component(self, framework: str, component_type: str, 
                                 component_name: str, specifications: Dict[str, Any]) -> str:
        """
        Generate dynamic component based on specifications
        
        Args:
            framework: Target framework
            component_type: Type of component
            component_name: Name of the component
            specifications: Detailed specifications for generation
            
        Returns:
            Generated component code
        """
        self.logger.info(f"Generating dynamic component: {component_name}")
        
        # Get base template
        base_template = self._get_base_template(framework, component_type)
        
        # Apply specifications
        enhanced_template = self._apply_specifications(base_template, specifications)
        
        # Generate component variables
        template_vars = self._generate_template_vars(
            framework, component_type, component_name, specifications
        )
        
        # Render final component
        template = Template(enhanced_template)
        generated_code = template.render(**template_vars)
        
        return generated_code
    
    def _get_base_template(self, framework: str, component_type: str) -> str:
        """Get base template for component type"""
        
        # Framework-specific base templates
        base_templates = {
            'python': {
                'class': '''#!/usr/bin/env python3
"""
{{ component_name }} {{ component_type }} for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

{% if imports %}
{% for import_line in imports %}
{{ import_line }}
{% endfor %}
{% endif %}

class {{ component_name|title }}{{ component_type|title }}:
    """{{ description or 'Auto-generated ' + component_type }}"""
    
    def __init__(self{% if init_params %}, {{ init_params|join(', ') }}{% endif %}):
        """Initialize {{ component_name }} {{ component_type }}"""
        {% if init_body %}
        {% for line in init_body %}
        {{ line }}
        {% endfor %}
        {% else %}
        pass
        {% endif %}
    
    {% if methods %}
    {% for method in methods %}
    def {{ method.name }}(self{% if method.params %}, {{ method.params|join(', ') }}{% endif %}):
        """{{ method.description or 'Auto-generated method' }}"""
        {% if method.body %}
        {% for line in method.body %}
        {{ line }}
        {% endfor %}
        {% else %}
        pass
        {% endif %}
    
    {% endfor %}
    {% endif %}
''',
                'function': '''#!/usr/bin/env python3
"""
{{ component_name }} functions for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

{% if imports %}
{% for import_line in imports %}
{{ import_line }}
{% endfor %}
{% endif %}

{% if functions %}
{% for function in functions %}
def {{ function.name }}({% if function.params %}{{ function.params|join(', ') }}{% endif %}):
    """{{ function.description or 'Auto-generated function' }}"""
    {% if function.body %}
    {% for line in function.body %}
    {{ line }}
    {% endfor %}
    {% else %}
    pass
    {% endif %}

{% endfor %}
{% endif %}
'''
            },
            'javascript': {
                'class': '''/**
 * {{ component_name }} {{ component_type }} for {{ project_name }}
 * Created by {{ generator }} at {{ timestamp }}
 */

{% if imports %}
{% for import_line in imports %}
{{ import_line }}
{% endfor %}
{% endif %}

class {{ component_name|title }}{{ component_type|title }} {
    {% if constructor_params %}
    constructor({{ constructor_params|join(', ') }}) {
        {% for line in constructor_body %}
        {{ line }}
        {% endfor %}
    }
    {% endif %}
    
    {% if methods %}
    {% for method in methods %}
    {{ method.name }}({% if method.params %}{{ method.params|join(', ') }}{% endif %}) {
        {% if method.body %}
        {% for line in method.body %}
        {{ line }}
        {% endfor %}
        {% else %}
        // Auto-generated method
        {% endif %}
    }
    
    {% endfor %}
    {% endif %}
}

{% if exports %}
{% for export in exports %}
{{ export }}
{% endfor %}
{% endif %}
''',
                'function': '''/**
 * {{ component_name }} functions for {{ project_name }}
 * Created by {{ generator }} at {{ timestamp }}
 */

{% if imports %}
{% for import_line in imports %}
{{ import_line }}
{% endfor %}
{% endif %}

{% if functions %}
{% for function in functions %}
function {{ function.name }}({% if function.params %}{{ function.params|join(', ') }}{% endif %}) {
    {% if function.body %}
    {% for line in function.body %}
    {{ line }}
    {% endfor %}
    {% else %}
    // Auto-generated function
    {% endif %}
}

{% endfor %}
{% endif %}

{% if exports %}
{% for export in exports %}
{{ export }}
{% endfor %}
{% endif %}
'''
            }
        }
        
        # Get appropriate template
        framework_templates = base_templates.get(framework, {})
        return framework_templates.get(component_type, framework_templates.get('class', ''))
    
    def _apply_specifications(self, base_template: str, specifications: Dict[str, Any]) -> str:
        """Apply specifications to base template"""
        
        # Add custom template blocks based on specifications
        enhanced_template = base_template
        
        # Add custom imports
        if 'custom_imports' in specifications:
            import_block = ""
            for imp in specifications['custom_imports']:
                import_block += f"{imp}\n"
            import_block += "\n"
            enhanced_template = import_block + enhanced_template
        
        # Add custom methods/functions
        if 'custom_methods' in specifications:
            for method in specifications['custom_methods']:
                params_str = ', ' + ', '.join(method.get('params', [])) if method.get('params') else ''
                method_template = f"""
    def {method['name']}(self{params_str}):
        \"\"\"{method.get('description', 'Custom method')}\"\"\"
        """
                # Add method body
                for line in method.get('body', ['pass']):
                    method_template += f"        {line}\n"
                enhanced_template += method_template
        
        return enhanced_template
    
    def _generate_template_vars(self, framework: str, component_type: str, 
                              component_name: str, specifications: Dict[str, Any]) -> Dict[str, Any]:
        """Generate template variables from specifications"""
        
        base_vars = {
            'component_name': component_name,
            'component_type': component_type,
            'framework': framework,
            'project_name': specifications.get('project_name', 'Generated Project'),
            'generator': 'PTG Enhanced Component Manager',
            'timestamp': datetime.now().isoformat(),
            'description': specifications.get('description', f'Auto-generated {component_type}')
        }
        
        # Add framework-specific variables
        if framework == 'python':
            base_vars.update({
                'imports': specifications.get('imports', []),
                'init_params': specifications.get('init_params', []),
                'init_body': specifications.get('init_body', []),
                'methods': specifications.get('methods', []),
                'functions': specifications.get('functions', [])
            })
        elif framework == 'javascript':
            base_vars.update({
                'imports': specifications.get('imports', []),
                'constructor_params': specifications.get('constructor_params', []),
                'constructor_body': specifications.get('constructor_body', []),
                'methods': specifications.get('methods', []),
                'functions': specifications.get('functions', []),
                'exports': specifications.get('exports', [])
            })
        
        # Add custom variables from specifications
        base_vars.update(specifications.get('custom_vars', {}))
        
        return base_vars
    
    def validate_component_specifications(self, framework: str, component_type: str, 
                                        specifications: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Validate component specifications
        
        Args:
            framework: Target framework
            component_type: Type of component
            specifications: Component specifications
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        errors = []
        
        # Required fields validation
        required_fields = ['project_name']
        for field in required_fields:
            if field not in specifications:
                errors.append(f"Missing required field: {field}")
        
        # Framework-specific validation
        if framework == 'python':
            if 'methods' in specifications:
                for i, method in enumerate(specifications['methods']):
                    if 'name' not in method:
                        errors.append(f"Method {i} missing 'name' field")
                    if not method['name'].isidentifier():
                        errors.append(f"Method name '{method['name']}' is not a valid Python identifier")
        
        elif framework == 'javascript':
            if 'methods' in specifications:
                for i, method in enumerate(specifications['methods']):
                    if 'name' not in method:
                        errors.append(f"Method {i} missing 'name' field")
        
        # Custom validation rules
        if framework in self.validation_rules:
            framework_rules = self.validation_rules[framework]
            if component_type in framework_rules:
                for rule in framework_rules[component_type]:
                    if not rule(specifications):
                        errors.append(f"Custom validation failed: {rule.__name__}")
        
        return len(errors) == 0, errors
    
    def auto_configure_component(self, project_path: Union[str, Path], framework: str, 
                               component_type: str, component_name: str) -> Dict[str, Any]:
        """
        Auto-configure component based on project structure
        
        Args:
            project_path: Path to the project
            framework: Target framework
            component_type: Type of component
            component_name: Name of the component
            
        Returns:
            Auto-generated configuration
        """
        self.logger.info(f"Auto-configuring component: {component_name}")
        
        project_path = Path(project_path)
        config = {
            'project_name': project_path.name,
            'auto_configured': True,
            'configuration_timestamp': datetime.now().isoformat()
        }
        
        # Analyze project structure
        structure = self._analyze_project_structure(project_path)
        config['project_structure'] = structure
        
        # Framework-specific auto-configuration
        if framework == 'python':
            python_config = self._auto_configure_python(project_path, component_type, structure)
            config.update(python_config)
        elif framework == 'javascript':
            js_config = self._auto_configure_javascript(project_path, component_type, structure)
            config.update(js_config)
        
        return config
    
    def _analyze_project_structure(self, project_path: Path) -> Dict[str, Any]:
        """Analyze project structure for auto-configuration"""
        
        structure = {
            'has_src': (project_path / 'src').exists(),
            'has_tests': (project_path / 'tests').exists(),
            'has_config': (project_path / 'config').exists(),
            'files': [],
            'directories': []
        }
        
        # Scan for important files
        important_files = [
            'requirements.txt', 'package.json', 'setup.py', 'pyproject.toml',
            'Dockerfile', 'docker-compose.yml', '.env', 'config.yaml'
        ]
        
        for file_name in important_files:
            if (project_path / file_name).exists():
                structure['files'].append(file_name)
        
        # Scan directories
        for item in project_path.iterdir():
            if item.is_dir() and not item.name.startswith('.'):
                structure['directories'].append(item.name)
        
        return structure
    
    def _auto_configure_python(self, project_path: Path, component_type: str, 
                             structure: Dict[str, Any]) -> Dict[str, Any]:
        """Auto-configure Python components"""
        
        config = {
            'imports': ['from typing import Dict, List, Any, Optional'],
            'init_params': [],
            'init_body': ['pass'],
            'methods': []
        }
        
        # Add common imports based on component type
        if component_type == 'model':
            if 'sqlalchemy' in str(project_path):
                config['imports'].extend([
                    'from sqlalchemy import Column, Integer, String, DateTime',
                    'from sqlalchemy.ext.declarative import declarative_base',
                    'from datetime import datetime'
                ])
            elif 'mongoengine' in str(project_path):
                config['imports'].extend([
                    'from mongoengine import Document, fields',
                    'from datetime import datetime'
                ])
        
        elif component_type == 'service':
            config['imports'].append('import logging')
            config['init_body'] = ['self.logger = logging.getLogger(__name__)']
            config['methods'].append({
                'name': 'process',
                'params': ['data'],
                'description': 'Process data',
                'body': ['return data']
            })
        
        return config
    
    def _auto_configure_javascript(self, project_path: Path, component_type: str, 
                                 structure: Dict[str, Any]) -> Dict[str, Any]:
        """Auto-configure JavaScript components"""
        
        config = {
            'imports': [],
            'constructor_params': [],
            'constructor_body': [],
            'methods': [],
            'exports': []
        }
        
        # Add common patterns based on component type
        if component_type == 'component':
            if 'package.json' in structure['files']:
                # Check if React project
                package_json_path = project_path / 'package.json'
                if package_json_path.exists():
                    with open(package_json_path) as f:
                        package_data = json.load(f)
                        deps = package_data.get('dependencies', {})
                        
                        if 'react' in deps:
                            config['imports'].append("import React from 'react';")
                            config['exports'].append("export default {{ component_name|title }};")
        
        elif component_type == 'service':
            config['methods'].append({
                'name': 'process',
                'params': ['data'],
                'description': 'Process data',
                'body': ['return data;']
            })
        
        return config
    
    def get_component_usage_stats(self, project_path: str) -> Dict[str, Any]:
        """Get component usage statistics"""
        
        stats = {
            'total_components': 0,
            'components_by_framework': {},
            'components_by_type': {},
            'recent_components': [],
            'most_used_frameworks': []
        }
        
        # Read component history if available
        history_file = Path(project_path) / '.ptg' / 'component_history.json'
        if history_file.exists():
            with open(history_file) as f:
                history = json.load(f)
                
            stats['total_components'] = len(history)
            
            # Count by framework
            for component in history:
                framework = component.get('framework', 'unknown')
                component_type = component.get('type', 'unknown')
                
                if framework not in stats['components_by_framework']:
                    stats['components_by_framework'][framework] = 0
                stats['components_by_framework'][framework] += 1
                
                if component_type not in stats['components_by_type']:
                    stats['components_by_type'][component_type] = 0
                stats['components_by_type'][component_type] += 1
            
            # Get recent components (last 10)
            stats['recent_components'] = history[-10:]
            
            # Most used frameworks
            framework_counts = stats['components_by_framework']
            stats['most_used_frameworks'] = sorted(
                framework_counts.items(), 
                key=lambda x: x[1], 
                reverse=True
            )[:5]
        
        return stats
    
    def backup_component(self, project_path: str, framework: str, 
                        component_type: str, component_name: str) -> bool:
        """Create backup of component before modification"""
        
        try:
            component_config = self.get_component_info(framework, component_type)
            if not component_config:
                return False
            
            target_path = Path(project_path) / component_config["path"].format(name=component_name.lower())
            
            if target_path.exists():
                backup_dir = Path(project_path) / '.ptg' / 'backups'
                backup_dir.mkdir(parents=True, exist_ok=True)
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_name = f"{component_name}_{component_type}_{timestamp}.bak"
                backup_path = backup_dir / backup_name
                
                import shutil
                shutil.copy2(target_path, backup_path)
                
                self.logger.info(f"Component backed up to: {backup_path}")
                return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Error backing up component: {str(e)}")
            return False