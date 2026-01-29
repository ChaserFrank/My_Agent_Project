"""
Task Manager Tool
Creates, tracks, and manages tasks and reminders
"""

import json
import os
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from enum import Enum


class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskManager:
    """Manages tasks and reminders."""
    
    def __init__(self, storage_file: str = "tasks.json"):
        self.storage_file = storage_file
        self.tasks = self._load_tasks()
    
    def _load_tasks(self) -> List[Dict[str, Any]]:
        """Load tasks from storage file."""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def _save_tasks(self) -> None:
        """Save tasks to storage file."""
        with open(self.storage_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def _generate_task_id(self) -> str:
        """Generate a unique task ID."""
        if not self.tasks:
            return "TASK-001"
        
        last_id = max(int(task['id'].split('-')[1]) for task in self.tasks)
        return f"TASK-{str(last_id + 1).zfill(3)}"
    
    def create_task(self, task_details: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new task."""
        task_id = self._generate_task_id()
        
        task = {
            "id": task_id,
            "title": task_details.get("title", "Untitled Task"),
            "description": task_details.get("description", ""),
            "priority": task_details.get("priority", TaskPriority.MEDIUM.value),
            "status": TaskStatus.PENDING.value,
            "due_date": task_details.get("due_date"),
            "tags": task_details.get("tags", []),
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
            "completed_at": None
        }
        
        self.tasks.append(task)
        self._save_tasks()
        
        return {
            "action": "create",
            "task": task,
            "status": "success",
            "message": f"Task {task_id} created successfully"
        }
    
    def list_tasks(self, filters: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """List tasks with optional filters."""
        filtered_tasks = self.tasks.copy()
        
        if filters:
            if "status" in filters:
                filtered_tasks = [t for t in filtered_tasks if t["status"] == filters["status"]]
            
            if "priority" in filters:
                filtered_tasks = [t for t in filtered_tasks if t["priority"] == filters["priority"]]
            
            if "tag" in filters:
                filtered_tasks = [t for t in filtered_tasks if filters["tag"] in t.get("tags", [])]
            
            if "overdue" in filters and filters["overdue"]:
                now = datetime.utcnow().isoformat()
                filtered_tasks = [
                    t for t in filtered_tasks 
                    if t.get("due_date") and t["due_date"] < now and t["status"] != TaskStatus.COMPLETED.value
                ]
        
        return {
            "action": "list",
            "tasks": filtered_tasks,
            "count": len(filtered_tasks),
            "status": "success"
        }
    
    def update_task(self, task_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing task."""
        task = next((t for t in self.tasks if t["id"] == task_id), None)
        
        if not task:
            return {
                "action": "update",
                "status": "error",
                "error": f"Task {task_id} not found"
            }
        
        # Update allowed fields
        allowed_fields = ["title", "description", "priority", "status", "due_date", "tags"]
        for field in allowed_fields:
            if field in updates:
                task[field] = updates[field]
        
        task["updated_at"] = datetime.utcnow().isoformat()
        
        # Set completion time if status changed to completed
        if updates.get("status") == TaskStatus.COMPLETED.value:
            task["completed_at"] = datetime.utcnow().isoformat()
        
        self._save_tasks()
        
        return {
            "action": "update",
            "task": task,
            "status": "success",
            "message": f"Task {task_id} updated successfully"
        }
    
    def delete_task(self, task_id: str) -> Dict[str, Any]:
        """Delete a task."""
        task = next((t for t in self.tasks if t["id"] == task_id), None)
        
        if not task:
            return {
                "action": "delete",
                "status": "error",
                "error": f"Task {task_id} not found"
            }
        
        self.tasks.remove(task)
        self._save_tasks()
        
        return {
            "action": "delete",
            "task_id": task_id,
            "status": "success",
            "message": f"Task {task_id} deleted successfully"
        }
    
    def complete_task(self, task_id: str) -> Dict[str, Any]:
        """Mark a task as completed."""
        return self.update_task(task_id, {
            "status": TaskStatus.COMPLETED.value
        })
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get task statistics."""
        total = len(self.tasks)
        by_status = {}
        by_priority = {}
        
        for task in self.tasks:
            status = task["status"]
            priority = task["priority"]
            
            by_status[status] = by_status.get(status, 0) + 1
            by_priority[priority] = by_priority.get(priority, 0) + 1
        
        # Count overdue tasks
        now = datetime.utcnow().isoformat()
        overdue = sum(
            1 for t in self.tasks 
            if t.get("due_date") and t["due_date"] < now and t["status"] != TaskStatus.COMPLETED.value
        )
        
        return {
            "total_tasks": total,
            "by_status": by_status,
            "by_priority": by_priority,
            "overdue_tasks": overdue,
            "completion_rate": round(
                (by_status.get(TaskStatus.COMPLETED.value, 0) / total * 100) if total > 0 else 0,
                2
            )
        }


# Global task manager instance
_task_manager = None


def get_task_manager() -> TaskManager:
    """Get or create the global task manager instance."""
    global _task_manager
    if _task_manager is None:
        _task_manager = TaskManager()
    return _task_manager


def manage_tasks(action: str, task_details: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Manages user tasks and reminders.
    
    Args:
        action: Action to perform ('create', 'list', 'update', 'delete', 'complete')
        task_details: Task information (varies by action)
    
    Returns:
        Dictionary containing the operation result
    """
    try:
        manager = get_task_manager()
        
        if action == "create":
            if not task_details:
                return {
                    "status": "error",
                    "error": "task_details required for create action"
                }
            return manager.create_task(task_details)
        
        elif action == "list":
            filters = task_details if task_details else {}
            return manager.list_tasks(filters)
        
        elif action == "update":
            if not task_details or "task_id" not in task_details:
                return {
                    "status": "error",
                    "error": "task_id required for update action"
                }
            task_id = task_details.pop("task_id")
            return manager.update_task(task_id, task_details)
        
        elif action == "delete":
            if not task_details or "task_id" not in task_details:
                return {
                    "status": "error",
                    "error": "task_id required for delete action"
                }
            return manager.delete_task(task_details["task_id"])
        
        elif action == "complete":
            if not task_details or "task_id" not in task_details:
                return {
                    "status": "error",
                    "error": "task_id required for complete action"
                }
            return manager.complete_task(task_details["task_id"])
        
        elif action == "statistics":
            return manager.get_statistics()
        
        else:
            return {
                "status": "error",
                "error": f"Unknown action: {action}"
            }
            
    except Exception as e:
        return {
            "action": action,
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


if __name__ == "__main__":
    # Test the task manager
    print("Creating task:")
    result = manage_tasks("create", {
        "title": "Complete project documentation",
        "description": "Write comprehensive docs for the project",
        "priority": "high",
        "due_date": (datetime.utcnow() + timedelta(days=7)).isoformat()
    })
    print(json.dumps(result, indent=2))
    
    print("\nListing tasks:")
    result = manage_tasks("list")
    print(json.dumps(result, indent=2))