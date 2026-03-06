import { useEffect, useState } from "react";
import {
  getSabritas,
  createSabrita,
  updateSabrita,
  deleteSabrita,
} from "./services/api";

export default function App() {
  const [sabritas, setSabritas] = useState([]);
  const [editingId, setEditingId] = useState(null);

  const [form, setForm] = useState({
    nombre: "",
    marca: "",
    sabor: "",
    precio: "",
    cantidad: "",
  });

  const loadSabritas = async () => {
    const data = await getSabritas();
    setSabritas(data); // data ya es el array descifrado: [{ id, nombre, marca, ... }]
  };

  useEffect(() => {
    loadSabritas();
  }, []);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const limpiarFormulario = () => {
    setForm({ nombre: "", marca: "", sabor: "", precio: "", cantidad: "" });
    setEditingId(null);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (editingId) {
      await updateSabrita(editingId, form);
    } else {
      await createSabrita(form);
    }
    limpiarFormulario();
    loadSabritas();
  };

  const handleEdit = (sabrita) => {
    // sabrita ya tiene { id, nombre, marca, sabor, precio, cantidad }
    setForm({
      nombre:   sabrita.nombre,
      marca:    sabrita.marca,
      sabor:    sabrita.sabor,
      precio:   sabrita.precio,
      cantidad: sabrita.cantidad,
    });
    setEditingId(sabrita.id);
  };

  const handleDelete = async (id) => {
    if (confirm("¿Eliminar sabrita?")) {
      await deleteSabrita(id);
      loadSabritas();
    }
  };

  return (
    <div
      style={{
        minHeight: "100vh",
        minWidth: "100vw",
        background:
          "linear-gradient(180deg, #0b2d72a1 0%, #0991c27c 35%, #9cd6ffaa 70%, #629fadcf 100%)",
        padding: "40px 10px",
      }}
    >
      <div className="card shadow-lg border-0 rounded-4 mx-auto" style={{ maxWidth: "90%" }}>

        {/* HEADER */}
        <div
          className="card-header text-center text-white"
          style={{
            background: "#0B2D72",
            fontSize: "24px",
            fontWeight: "bold",
            padding: "20px",
            borderTopLeftRadius: "15px",
            borderTopRightRadius: "15px",
          }}
        >
          Gestión de productos
        </div>

        <div className="card-body p-4">

          {/* FORMULARIO */}
          <form onSubmit={handleSubmit}>
            <div className="row g-3">

              <div className="col-12 col-md-6 col-lg-3">
                <input
                  className="form-control"
                  name="nombre"
                  placeholder="Nombre"
                  value={form.nombre}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="col-12 col-md-6 col-lg-2">
                <input
                  className="form-control"
                  name="marca"
                  placeholder="Marca"
                  value={form.marca}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="col-12 col-md-6 col-lg-2">
                <input
                  className="form-control"
                  name="sabor"
                  placeholder="Sabor"
                  value={form.sabor}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="col-6 col-md-3 col-lg-2">
                <input
                  type="number"
                  className="form-control"
                  name="precio"
                  placeholder="Precio"
                  value={form.precio}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="col-6 col-md-3 col-lg-1">
                <input
                  type="number"
                  className="form-control"
                  name="cantidad"
                  placeholder="Cant."
                  value={form.cantidad}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="col-12 col-lg-2 d-flex gap-2">
                <button
                  className="btn text-white w-100"
                  style={{ background: "#0992C2",  color: "#fff" }}
                >
                  {editingId ? "Actualizar" : "Crear"}
                </button>

                <button
                  type="button"
                  className="btn"
                  style={{ background: "#629FAD", color: "#fff" }}
                  onClick={limpiarFormulario}
                >
                  Limpiar
                </button>
              </div>

            </div>
          </form>

          <hr className="my-4" />

          {/* TABLA */}
          <div className="table-responsive">
            <table className="table table-hover align-middle">

              <thead style={{ background: "#e6c985" }}>
                <tr>
                  <th>Nombre</th>
                  <th>Marca</th>
                  <th>Sabor</th>
                  <th>Precio</th>
                  <th>Cantidad</th>
                  <th width="180">Acciones</th>
                </tr>
              </thead>

              <tbody>
                {sabritas.map((s) => (
                  <tr key={s.id}>
                    {/* s ya tiene los campos directamente, sin .plaintext */}
                    <td>{s.nombre}</td>
                    <td>{s.marca}</td>
                    <td>{s.sabor}</td>
                    <td>${s.precio}</td>
                    <td>{s.cantidad}</td>
                    <td>
                      <button
                        className="btn btn-sm me-2"
                        style={{ background: "#0992C2", color: "#fff" }}
                        onClick={() => handleEdit(s)}
                      >
                        Editar
                      </button>
                      <button
                        className="btn btn-danger btn-sm"
                        onClick={() => handleDelete(s.id)}
                      >
                        Eliminar
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>

            </table>
          </div>

        </div>
      </div>
    </div>
  );
}