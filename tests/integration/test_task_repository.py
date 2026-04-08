import pytest
from src.sesion_4.task_repository import init_db, add_task, get_all_tasks, get_tasks_by_status

@pytest.fixture
def temp_db(tmp_path):
    """
    Fixture que crea una base de datos temporal para cada test.
    tmp_path es un fixture nativo de pytest que provee un directorio temporal único.
    """
    db_file = tmp_path / "test_tasks.db"
    db_path = str(db_file)
    init_db(db_path)
    return db_path

def test_add_task_persistence(temp_db):
    """Valida que una tarea se guarde y recupere correctamente."""
    # Arrange
    title = "Comprar pan"
    status = "pending"

    # Act
    add_task(title, status, db_path=temp_db)
    tasks = get_all_tasks(db_path=temp_db)

    # Assert
    assert len(tasks) == 1
    # tasks[0] es una tupla (id, title, status)
    assert tasks[0][1] == title
    assert tasks[0][2] == status

def test_get_tasks_by_status_filtering(temp_db):
    """Valida que el filtrado por estado funcione sobre la base de datos."""
    # Arrange
    add_task("Tarea 1", "pending", db_path=temp_db)
    add_task("Tarea 2", "completed", db_path=temp_db)
    add_task("Tarea 3", "pending", db_path=temp_db)

    # Act
    pending_tasks = get_tasks_by_status("pending", db_path=temp_db)
    completed_tasks = get_tasks_by_status("completed", db_path=temp_db)

    # Assert
    assert len(pending_tasks) == 2
    assert all(t[2] == "pending" for t in pending_tasks)
    assert len(completed_tasks) == 1
    assert completed_tasks[0][1] == "Tarea 2"

def test_get_all_tasks_empty_db(temp_db):
    """Verifica el comportamiento con una base de datos recién inicializada."""
    # Act
    tasks = get_all_tasks(db_path=temp_db)

    # Assert
    assert isinstance(tasks, list)
    assert len(tasks) == 0

@pytest.mark.parametrize("invalid_title", ["", "   ", None])
def test_add_task_empty_title_raises_error(temp_db, invalid_title):
    """
    Regla de negocio: No se deben permitir tareas sin título.
    Se espera que el repositorio lance un ValueError.
    """
    # Act & Assert
    with pytest.raises(ValueError):
        add_task(title=invalid_title, status="pending", db_path=temp_db)

@pytest.mark.parametrize("invalid_status", ["started", "done", "in_progress", "123"])
def test_add_task_invalid_status_raises_error(temp_db, invalid_status):
    """
    Regla de negocio: Solo se deben permitir estados específicos (ej: pending, completed).
    Se espera que el repositorio lance un ValueError.
    """
    # Act & Assert
    with pytest.raises(ValueError):
        add_task(title="Nueva tarea", status=invalid_status, db_path=temp_db)

def test_get_tasks_by_status_strict_filtering(temp_db):
    """
    Comprueba que solo se devuelven las tareas del estado solicitado
    y que no hay filtraciones de otros estados.
    """
    # Arrange
    add_task("Tarea Pendiente 1", "pending", db_path=temp_db)
    add_task("Tarea Completada 1", "completed", db_path=temp_db)
    add_task("Tarea Pendiente 2", "pending", db_path=temp_db)

    # Act
    results = get_tasks_by_status("pending", db_path=temp_db)

    # Assert
    assert len(results) == 2
    titles = [t[1] for t in results]
    assert "Tarea Pendiente 1" in titles
    assert "Tarea Pendiente 2" in titles
    assert "Tarea Completada 1" not in titles
    assert all(t[2] == "pending" for t in results)