package app

import (
	"fmt"
	"log"
	"net/http"
	"slices"

	"github.com/Zadigo/httprouter/internal/app/middlewares"
	"github.com/Zadigo/httprouter/internal/models"
	"github.com/Zadigo/httprouter/internal/utils"
	"github.com/Zadigo/httprouter/internal/utils/requests"
	"github.com/gorilla/websocket"
)

type DatabaseTable struct {
	Id string `json:"id,omitempty"`
	Name string `json:"name,omitempty"`
}

type DatabaseSchema struct {
	Id string `json:"id,omitempty"`
	Name string `json:"name,omitempty"`
	Tables []DatabaseTable `json:"tables,omitempty"`
}

type CheckoutEndpoints struct {
	Id string `json:"id,omitempty"`
	Methods []string `json:"methods,omitempty"`
	Endpoint string     `json:"endpoint,omitempty"`
	EndpointUuid string `json:"endpoint_uuid,omitempty"`
	DatabaseSchema DatabaseSchema `json:"database_schema,omitempty"`
}

type CheckoutResponse struct {
	PublicEndpoints []CheckoutEndpoints `json:"public_endpoints,omitempty"`
}

// BaseRoutes provides default handlers that will
// be used to handle the incoming HTTP requests to the
// the Django database endpoints
type BaseRoutes struct {}

// Returns information about the database.
func (b *BaseRoutes) GetInformation(r *http.Request) (response *CheckoutEndpoints, databaseId string, err error) {
	response = &CheckoutEndpoints{}
	databaseId = r.Context().Value(middlewares.DatabaseUuidKey).(string)

	url := fmt.Sprintf("http://127.0.0.1:8000/v1/databases/%s/checkout", databaseId)
	
	err = requests.SendRequest(url, http.MethodGet, nil, response)
	if err != nil {
		return nil, "", err
	}

	return response, databaseId, nil
}

func (b *BaseRoutes) canSendReques(methods []string, method string) bool {
	return slices.Contains(methods, method)
}

// Get a resource from the database.
func (b *BaseRoutes) Get(w http.ResponseWriter, r *http.Request) {
	response, databaseId, err := b.GetInformation(r)
	if err != nil {
		http.Error(w, "Failed to get information", http.StatusInternalServerError)
		return
	}

	if !b.canSendReques(response.Methods, http.MethodGet) {
		http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
		return
	}

	var content any

	url := fmt.Sprintf("http://127.0.0.1:8000/v1/databases/%s/checkout", databaseId)
	err = requests.SendRequest(url, http.MethodGet, nil, &content)

	utils.JsonResponse(w, content, http.StatusOK)
}

// Create a new resource in the database.
func (b *BaseRoutes) Post(w http.ResponseWriter, r *http.Request) {
}

// Update an existing resource in the database.
func (b *BaseRoutes) Put(w http.ResponseWriter, r *http.Request) {
}

// Partially update an existing resource in the database.
func (b *BaseRoutes) Patch(w http.ResponseWriter, r *http.Request) {
}

// Delete a resource from the database.
func (b *BaseRoutes) Delete(w http.ResponseWriter, r *http.Request) {
}

// Create a real-time connection to the database.
func (b *BaseRoutes) Connect(w http.ResponseWriter, r *http.Request) {
	upgrader := websocket.Upgrader{}
	conn, err := upgrader.Upgrade(w, r, nil)

	if err != nil {
		http.Error(w, "Failed to establish websocket connection", http.StatusInternalServerError)
		return
	}
	
	defer func() {
		conn.Close()
	}()

	middlewares.WsMiddleware(conn)

	for {
		var message models.WebsocketMessage
		err = conn.ReadJSON(&message)

		if err != nil {
			log.Println("❌ Read error:", err)
			break
		}
	}
}
